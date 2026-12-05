CREATE TABLE IF NOT EXISTS destiny_matches (
    match_id TEXT PRIMARY KEY,
    solar_system_id BIGINT NOT NULL CHECK (solar_system_id > 0),
    epoch BIGINT NOT NULL CHECK (epoch > 0),
    worker_id TEXT NOT NULL,
    worker_uid TEXT NOT NULL DEFAULT '',
    simulation_target TEXT NOT NULL,
    tick BIGINT NOT NULL DEFAULT 0 CHECK (tick >= 0),
    live_balls BIGINT NOT NULL DEFAULT 0 CHECK (live_balls >= 0),
    recovering BOOLEAN NOT NULL DEFAULT TRUE,
    retired BOOLEAN NOT NULL DEFAULT FALSE,
    UNIQUE (solar_system_id, match_id)
);

ALTER TABLE destiny_matches ADD COLUMN IF NOT EXISTS simulation_http_target TEXT;

CREATE UNIQUE INDEX IF NOT EXISTS destiny_one_match_per_worker
    ON destiny_matches (worker_id) WHERE NOT retired;

CREATE TABLE IF NOT EXISTS destiny_affinities (
    solar_system_id BIGINT NOT NULL,
    affinity_key TEXT NOT NULL CHECK (octet_length(affinity_key) BETWEEN 1 AND 1024),
    match_id TEXT NOT NULL,
    PRIMARY KEY (solar_system_id, affinity_key),
    FOREIGN KEY (solar_system_id, match_id) REFERENCES destiny_matches (solar_system_id, match_id)
);

CREATE INDEX IF NOT EXISTS destiny_affinities_by_match
    ON destiny_affinities (match_id);

CREATE TABLE IF NOT EXISTS destiny_allocation_intents (
    solar_system_id BIGINT NOT NULL,
    operation TEXT NOT NULL,
    token TEXT NOT NULL UNIQUE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    PRIMARY KEY (solar_system_id, operation)
);

CREATE TABLE IF NOT EXISTS destiny_worker_shutdowns (
    worker_id TEXT PRIMARY KEY,
    worker_uid TEXT NOT NULL,
    queued_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
