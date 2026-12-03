//! Both RPC adapters read the same committed frames. Visibility is computed
//! from a complete post-tick state, including stationary balls when the ego moves.
use crate::{
    engine::Frame,
    error::{Code, Error, Result},
    pb::{BallRecord, BallRef, FrameKind, MatchAuthority, TickHeader},
    simulation::check_route,
};
use futures_util::Stream;
use prost::Message;
use sqlx::{types::Json, PgPool, Row};
use std::{collections::BTreeMap, pin::Pin, time::Duration};

pub struct Chunk {
    pub header: TickHeader,
    pub upserts: Vec<BallRecord>,
    pub removals: Vec<BallRef>,
}
pub type Feed = Pin<Box<dyn Stream<Item = Result<Chunk>> + Send>>;
type Keys = BTreeMap<(i64, u64), BallRecord>;

fn project(records: Vec<BallRecord>, ego: Option<BallRef>) -> Result<Keys> {
    let identity = |record: &BallRecord| record.state.as_ref().and_then(|s| s.ball);
    let bubble = match ego {
        Some(eye) => {
            records
                .iter()
                .find(|r| identity(r) == Some(eye))
                .ok_or_else(|| Error::new(Code::NotFound, "observer lifetime has ended"))?
                .bubble_id
        }
        None => None,
    };
    let mut keys = BTreeMap::new();
    for record in records {
        let ball = identity(&record)
            .ok_or_else(|| Error::new(Code::Internal, "missing ball reference in journal"))?;
        if ego.is_none()
            || Some(ball) == ego
            || !record.is_cloaked
                && (record.is_global || bubble.is_some() && record.bubble_id == bubble)
        {
            keys.insert((ball.ball_id, ball.generation), record);
        }
    }
    Ok(keys)
}

fn chunks(header: TickHeader, before: &Keys, after: &Keys) -> Result<Vec<Chunk>> {
    let mut chunk = Chunk {
        header,
        upserts: vec![],
        removals: vec![],
    };
    // Budget for the outer header, ego, final flag and largest varint index.
    let budget = (1024 * 1024usize)
        .checked_sub(chunk.header.encoded_len() + 128)
        .ok_or_else(|| Error::new(Code::ResourceExhausted, "frame header exceeds chunk budget"))?;
    let mut completed = vec![];
    let mut used = 0;
    let changes =
        after
            .iter()
            .filter(|(k, v)| before.get(k) != Some(*v))
            .map(|(_, v)| (Some(v), None))
            .chain(before.keys().filter(|key| !after.contains_key(key)).map(
                |&(id, generation)| {
                    (
                        None,
                        Some(BallRef {
                            ball_id: id,
                            generation,
                        }),
                    )
                },
            ));
    for (record, removed) in changes {
        let size = record.map_or_else(|| removed.unwrap().encoded_len(), Message::encoded_len) + 11;
        if size > budget {
            return Err(Error::new(
                Code::ResourceExhausted,
                "record exceeds chunk budget",
            ));
        }
        if used + size > budget {
            let mut next = chunk.header.clone();
            next.chunk_index += 1;
            completed.push(chunk);
            chunk = Chunk {
                header: next,
                upserts: vec![],
                removals: vec![],
            };
            used = 0;
        }
        used += size;
        if let Some(record) = record {
            chunk.upserts.push(*record);
        }
        if let Some(removed) = removed {
            chunk.removals.push(removed);
        }
    }
    chunk.header.final_chunk = true;
    completed.push(chunk);
    Ok(completed)
}

pub fn watch(
    pool: PgPool,
    owner: MatchAuthority,
    worker: Option<String>,
    ego: Option<BallRef>,
    after_tick: Option<u64>,
) -> Feed {
    Box::pin(async_stream::try_stream! {
        let mut previous = Keys::new();
        let mut cursor = after_tick;
        let mut bootstrap = true;
        loop {
            let mut tx = pool.begin().await.map_err(Error::from)?;
            let row = sqlx::query("SELECT solar_system_id,epoch,worker_id,retired,recovering,tick FROM destiny_matches WHERE match_id=$1 FOR SHARE")
                .bind(&owner.match_id).fetch_optional(&mut *tx).await.map_err(Error::from)?
                .ok_or_else(|| Error::new(Code::NotFound, "unknown match"))?;
            check_route(&row, &owner, worker.as_deref())?;
            let latest = row.get::<i64, _>("tick") as u64;
            let tick = if bootstrap { cursor.unwrap_or(latest) } else { cursor.unwrap() + 1 };
            if bootstrap && cursor.is_some() {
                let first: i64 = sqlx::query_scalar("SELECT first_tick FROM destiny_epoch_starts WHERE match_id=$1 AND epoch=$2")
                    .bind(&owner.match_id).bind(owner.epoch as i64).fetch_one(&mut *tx).await.map_err(Error::from)?;
                if tick < first as u64 || tick > latest { Err(Error::new(Code::OutOfRange, "cursor outside this ownership epoch"))?; }
            }
            if tick > latest {
                tx.commit().await.map_err(Error::from)?;
                tokio::time::sleep(Duration::from_millis(50)).await;
                continue;
            }
            let row = sqlx::query("SELECT tick_interval_ms, frame FROM destiny_ticks WHERE match_id=$1 AND tick=$2")
                .bind(&owner.match_id).bind(tick as i64).fetch_optional(&mut *tx).await.map_err(Error::from)?
                .ok_or_else(|| Error::new(Code::OutOfRange, "tick unavailable, request a snapshot"))?;
            let interval: i32 = row.get("tick_interval_ms");
            let Json(frame) = row.get::<Json<Frame>, _>("frame");
            tx.commit().await.map_err(Error::from)?;
            let current = project(frame.records, ego)?;
            if !bootstrap || cursor.is_none() {
                let kind = if bootstrap { FrameKind::Snapshot } else { FrameKind::Delta };
                let header = TickHeader { authority: Some(owner.clone()), tick, tick_interval_ms: interval as u32, kind: kind as i32, chunk_index: 0, final_chunk: false };
                for chunk in chunks(header, &previous, &current)? { yield chunk; }
            }
            previous = current;
            cursor = Some(tick);
            bootstrap = false;
        }
    })
}
