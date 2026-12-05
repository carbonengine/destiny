-- The fenced match row serializes admission, retirement, recovery and tick commits.
CREATE TABLE IF NOT EXISTS destiny_pending (
    sequence BIGSERIAL PRIMARY KEY,
    match_id TEXT NOT NULL REFERENCES destiny_matches(match_id),
    principal TEXT NOT NULL,
    command_id BYTEA NOT NULL CHECK (octet_length(command_id) = 16),
    request BYTEA NOT NULL,
    UNIQUE (match_id, principal, command_id)
);
CREATE INDEX IF NOT EXISTS destiny_pending_order ON destiny_pending(match_id, sequence);

CREATE TABLE IF NOT EXISTS destiny_receipts (
    match_id TEXT NOT NULL REFERENCES destiny_matches(match_id),
    principal TEXT NOT NULL,
    command_id BYTEA NOT NULL,
    request BYTEA NOT NULL,
    response BYTEA,
    rejection JSONB,
    PRIMARY KEY (match_id, principal, command_id),
    CHECK ((response IS NULL) <> (rejection IS NULL))
);

-- Keep the ordered inputs for native replay. Records are a post-commit read model.
CREATE TABLE IF NOT EXISTS destiny_epoch_starts (
    match_id TEXT NOT NULL REFERENCES destiny_matches(match_id),
    epoch BIGINT NOT NULL,
    first_tick BIGINT NOT NULL,
    PRIMARY KEY (match_id, epoch)
);

CREATE TABLE IF NOT EXISTS destiny_ticks (
    match_id TEXT NOT NULL REFERENCES destiny_matches(match_id),
    tick BIGINT NOT NULL CHECK (tick >= 0),
    tick_interval_ms INTEGER NOT NULL CHECK (tick_interval_ms > 0),
    commands JSONB NOT NULL,
    frame JSONB NOT NULL,
    PRIMARY KEY (match_id, tick)
);
