-- Extraction only. Do not execute: separate database schemas and trigger placeholders.

-- thesis-log-anomaly/app/context_integration_store.py:12-53

CREATE TABLE IF NOT EXISTS context_settings (
    id INTEGER PRIMARY KEY CHECK(id=1), namespace TEXT NOT NULL, version TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS context_jobs (
    event_id TEXT PRIMARY KEY, trace_id TEXT NOT NULL, trace_version INTEGER NOT NULL,
    document TEXT NOT NULL, state TEXT NOT NULL DEFAULT 'PENDING_CONTEXT',
    attempts INTEGER NOT NULL DEFAULT 0, next_at REAL NOT NULL DEFAULT 0,
    token TEXT, lease_until REAL, last_error TEXT, updated_at REAL NOT NULL,
    UNIQUE(trace_id, trace_version)
);
CREATE INDEX IF NOT EXISTS context_jobs_due ON context_jobs(state, next_at);
CREATE TABLE IF NOT EXISTS context_packages (
    package_id TEXT PRIMARY KEY, event_id TEXT UNIQUE NOT NULL REFERENCES context_jobs ON DELETE CASCADE,
    trace_id TEXT NOT NULL, trace_version INTEGER NOT NULL, document TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS context_attempts (
    id INTEGER PRIMARY KEY, event_id TEXT NOT NULL REFERENCES context_jobs ON DELETE CASCADE,
    attempted_at REAL NOT NULL, attempt INTEGER NOT NULL, code TEXT NOT NULL,
    retrieval_ms REAL NOT NULL, processing_ms REAL NOT NULL
);
CREATE TABLE IF NOT EXISTS context_status (
    id INTEGER PRIMARY KEY CHECK(id=1), state TEXT NOT NULL, heartbeat REAL NOT NULL, last_success REAL,
    error_code TEXT
);
CREATE TABLE IF NOT EXISTS context_counters (name TEXT PRIMARY KEY, value INTEGER NOT NULL);
CREATE VIEW IF NOT EXISTS analysis_readiness_queue AS
SELECT p.package_id,p.event_id,p.trace_id,p.trace_version,p.document FROM context_packages p
JOIN context_jobs j ON p.event_id=j.event_id WHERE j.state='READY_FOR_ANALYSIS';
CREATE TRIGGER IF NOT EXISTS enqueue_context_result AFTER INSERT ON results
BEGIN
    INSERT INTO context_jobs(event_id,trace_id,trace_version,document,updated_at)
    VALUES(NEW.idempotency_key,NEW.trace_id,NEW.trace_version,NEW.document,
           unixepoch('now')) ON CONFLICT DO NOTHING;
    INSERT INTO context_counters(name,value) SELECT 'duplicate_jobs_prevented',1 WHERE changes()=0
    ON CONFLICT(name) DO UPDATE SET value=value+1;
    UPDATE context_jobs SET state='SUPERSEDED',updated_at=unixepoch('now')
    WHERE trace_id=NEW.trace_id AND trace_version<(SELECT max(trace_version) FROM context_jobs WHERE trace_id=NEW.trace_id)
      AND state IN ('PENDING_CONTEXT','CONTEXT_RETRY_PENDING','READY_FOR_ANALYSIS',
                    'NEEDS_MORE_EVIDENCE','NEEDS_REVIEW');
END;


-- thesis-log-anomaly/app/gemini_package_api.py:28-29
CREATE TABLE IF NOT EXISTS gemini_generation_attempts (
                job_id TEXT PRIMARY KEY, run_id TEXT NOT NULL, started_at TEXT NOT NULL)

-- thesis-log-anomaly/app/incident_handoff.py:15-65

CREATE TABLE IF NOT EXISTS incident_outbox_source (
    id INTEGER PRIMARY KEY CHECK(id=1), source_id TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS incident_outbox (
    id INTEGER PRIMARY KEY AUTOINCREMENT, namespace TEXT NOT NULL, trace_id TEXT NOT NULL,
    trace_version INTEGER NOT NULL, detection_event_id TEXT NOT NULL, phase TEXT NOT NULL,
    source_state TEXT NOT NULL, occurred_at REAL NOT NULL, detection TEXT NOT NULL,
    context_package TEXT, workflow TEXT, source_error TEXT, outcome TEXT NOT NULL DEFAULT 'PENDING',
    attempts INTEGER NOT NULL DEFAULT 0, next_at REAL NOT NULL DEFAULT 0,
    claim_token TEXT, lease_until REAL, error_code TEXT
);
CREATE INDEX IF NOT EXISTS incident_outbox_pending ON incident_outbox(outcome,id);
CREATE TRIGGER IF NOT EXISTS incident_enqueue_detection AFTER INSERT ON results
WHEN {detection_filter}
BEGIN
    INSERT INTO incident_outbox(namespace,trace_id,trace_version,detection_event_id,phase,source_state,occurred_at,detection)
    SELECT namespace,NEW.trace_id,NEW.trace_version,NEW.idempotency_key,'DETECTION','ANOMALY',
           unixepoch('now'),NEW.document FROM context_settings WHERE id=1;
END;
CREATE TRIGGER IF NOT EXISTS incident_enqueue_context AFTER UPDATE OF state ON context_jobs
WHEN OLD.state<>NEW.state AND {context_filter}
BEGIN
    INSERT INTO incident_outbox(namespace,trace_id,trace_version,detection_event_id,phase,source_state,occurred_at,
                                detection,context_package,source_error)
    SELECT s.namespace,NEW.trace_id,NEW.trace_version,NEW.event_id,'CONTEXT',NEW.state,NEW.updated_at,
           NEW.document,p.document,NEW.last_error FROM context_settings s
    LEFT JOIN context_packages p ON p.event_id=NEW.event_id WHERE s.id=1 AND EXISTS (
        SELECT 1 FROM incident_outbox i WHERE i.detection_event_id=NEW.event_id AND i.phase='DETECTION');
END;
CREATE TRIGGER IF NOT EXISTS incident_enqueue_workflow AFTER UPDATE OF state ON workflow_jobs
WHEN OLD.state<>NEW.state
BEGIN
    INSERT INTO incident_outbox(namespace,trace_id,trace_version,detection_event_id,phase,source_state,occurred_at,
                                detection,context_package,workflow)
    SELECT s.namespace,c.trace_id,c.trace_version,c.event_id,'WORKFLOW',NEW.state,
           unixepoch('now'),c.document,p.document,
           json_object('job_id',NEW.job_id,'package_id',NEW.package_id,'detection_event_id',c.event_id,
             'trace_id',NEW.trace_id,'trace_version',NEW.trace_version,'state',NEW.state,
             'execution_id',NEW.execution_id,'dispatched_at',NEW.dispatched_at,'accepted_at',NEW.accepted_at,
             'analysis_started_at',NEW.analysis_started_at,'analysis_completed_at',NEW.analysis_completed_at,
             'persisted_at',NEW.persisted_at,'error_code',NEW.error_code,'superseded',NEW.superseded,
             'response_sha256',h.response_sha256,'response',h.document,'correlation',h.incident_correlation_key,
             'context_sha256',h.context_payload_sha256,'validation_status',h.validation_status,
             'evidence_event_ids',h.evidence_event_ids,'result_detection_event_id',h.detection_event_id)
    FROM context_packages p JOIN context_jobs c ON c.event_id=p.event_id JOIN context_settings s ON s.id=1
    LEFT JOIN workflow_incident_handoff h ON h.job_id=NEW.job_id
    WHERE p.package_id=NEW.package_id AND {workflow_filter} AND EXISTS (
        SELECT 1 FROM incident_outbox i WHERE i.detection_event_id=c.event_id AND i.phase='DETECTION');
END;


-- thesis-log-anomaly/app/incident_store.py:20-50

CREATE TABLE IF NOT EXISTS managed_incidents (
    id TEXT PRIMARY KEY, correlation TEXT UNIQUE NOT NULL, namespace TEXT NOT NULL, trace_id TEXT NOT NULL,
    trace_version INTEGER NOT NULL, phase_rank INTEGER NOT NULL, created_at REAL NOT NULL,
    last_detected REAL NOT NULL, document TEXT NOT NULL, UNIQUE(namespace,trace_id)
);
CREATE INDEX IF NOT EXISTS managed_incidents_order ON managed_incidents(last_detected DESC,id);
CREATE TABLE IF NOT EXISTS incident_revisions (
    incident_id TEXT NOT NULL REFERENCES managed_incidents, kind TEXT NOT NULL, source_id TEXT NOT NULL,
    trace_version INTEGER NOT NULL, payload_sha256 TEXT NOT NULL, document TEXT NOT NULL,
    PRIMARY KEY(incident_id,kind,source_id)
);
CREATE UNIQUE INDEX IF NOT EXISTS incident_detection_version ON incident_revisions(incident_id,trace_version)
WHERE kind='DETECTION';
CREATE TABLE IF NOT EXISTS incident_timeline (
    id INTEGER PRIMARY KEY, incident_id TEXT NOT NULL REFERENCES managed_incidents, event_key TEXT NOT NULL,
    event TEXT NOT NULL, occurred_at REAL NOT NULL, source TEXT NOT NULL, trace_version INTEGER NOT NULL,
    UNIQUE(incident_id,event_key)
);
CREATE INDEX IF NOT EXISTS incident_timeline_order ON incident_timeline(incident_id,occurred_at,id);
CREATE TABLE IF NOT EXISTS incident_status_history (
    id INTEGER PRIMARY KEY, incident_id TEXT NOT NULL REFERENCES managed_incidents, previous_status TEXT NOT NULL,
    new_status TEXT NOT NULL, actor_id TEXT NOT NULL, reason TEXT NOT NULL, changed_at REAL NOT NULL,
    record_version INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS incident_receipts (
    source_id TEXT NOT NULL, outbox_id INTEGER NOT NULL, incident_id TEXT, outcome TEXT NOT NULL,
    processed_at REAL NOT NULL, latency_ms REAL NOT NULL, PRIMARY KEY(source_id,outbox_id)
);
CREATE TABLE IF NOT EXISTS incident_metrics (name TEXT PRIMARY KEY, value INTEGER NOT NULL);


-- thesis-log-anomaly/app/monitoring_store.py:17-50

CREATE TABLE IF NOT EXISTS checkpoint (
    id INTEGER PRIMARY KEY CHECK(id=1), source TEXT NOT NULL, fingerprint TEXT NOT NULL,
    worker_version TEXT NOT NULL, floor REAL NOT NULL, cursor REAL NOT NULL,
    tiebreaker TEXT, last_event TEXT, last_poll REAL, updated_at REAL NOT NULL
);
CREATE TABLE IF NOT EXISTS traces (
    trace_id TEXT PRIMARY KEY, first_seen REAL NOT NULL, last_seen REAL NOT NULL,
    window_start REAL NOT NULL, version INTEGER NOT NULL, status TEXT NOT NULL,
    attempts INTEGER NOT NULL DEFAULT 0, next_at REAL NOT NULL DEFAULT 0,
    token TEXT, claimed_version INTEGER, lease_until REAL, last_detection_at REAL
);
CREATE TABLE IF NOT EXISTS observed (
    event_id TEXT PRIMARY KEY, trace_id TEXT NOT NULL REFERENCES traces ON DELETE CASCADE,
    payload TEXT NOT NULL, event_time REAL NOT NULL, conflicted INTEGER NOT NULL DEFAULT 0
);
CREATE INDEX IF NOT EXISTS observed_trace ON observed(trace_id);
CREATE TABLE IF NOT EXISTS results (
    idempotency_key TEXT PRIMARY KEY, trace_id TEXT NOT NULL REFERENCES traces ON DELETE CASCADE,
    trace_version INTEGER NOT NULL, detected_at REAL NOT NULL, document TEXT NOT NULL,
    UNIQUE(trace_id, trace_version)
);
CREATE TABLE IF NOT EXISTS failures (
    id INTEGER PRIMARY KEY, trace_id TEXT NOT NULL REFERENCES traces ON DELETE CASCADE,
    trace_version INTEGER NOT NULL, occurred_at REAL NOT NULL, error_code TEXT NOT NULL, document TEXT
);
CREATE TABLE IF NOT EXISTS metrics (name TEXT PRIMARY KEY, value REAL NOT NULL);
CREATE TABLE IF NOT EXISTS worker_status (
    id INTEGER PRIMARY KEY CHECK(id=1), state TEXT NOT NULL, updated_at REAL NOT NULL, error_code TEXT
);
CREATE VIEW IF NOT EXISTS detection_events AS
SELECT idempotency_key, trace_id, trace_version, detected_at, document FROM results
WHERE json_extract(document, '$.detection_status') = 'ANOMALY';


-- thesis-log-anomaly/app/producer_accounting.py:30-37

                CREATE TABLE IF NOT EXISTS events (
                    run TEXT, trace TEXT, sequence INTEGER, event_id TEXT, emission_timestamp TEXT,
                    late INTEGER, payload_hash TEXT, stderr TEXT, file TEXT,
                    PRIMARY KEY(run,trace,sequence), UNIQUE(run,trace,event_id)
                );
                CREATE TABLE IF NOT EXISTS seals (run TEXT, trace TEXT, body TEXT, PRIMARY KEY(run,trace));
            

-- thesis-log-anomaly/app/scenario_incident_store.py:17-19
CREATE TABLE IF NOT EXISTS incidents (
                request_digest TEXT PRIMARY KEY, signature TEXT NOT NULL, incident_id TEXT UNIQUE NOT NULL,
                created REAL NOT NULL, result TEXT, notification TEXT)

-- thesis-log-anomaly/app/scenario_incident_store.py:20-22
CREATE TABLE IF NOT EXISTS incident_views (
                incident_id TEXT PRIMARY KEY, replay_count INTEGER NOT NULL DEFAULT 0,
                last_replayed_at TEXT, context TEXT)

-- thesis-log-anomaly/app/storage.py:23-26
CREATE TABLE IF NOT EXISTS records (
                id uuid PRIMARY KEY, payload jsonb NOT NULL,
                created_at timestamptz NOT NULL DEFAULT now()
            )

-- thesis-log-anomaly/app/workflow_store.py:13-50

CREATE TABLE IF NOT EXISTS workflow_jobs (
    package_id TEXT PRIMARY KEY, trace_id TEXT NOT NULL, trace_version INTEGER NOT NULL,
    job_id TEXT UNIQUE, signature TEXT, state TEXT NOT NULL DEFAULT 'PENDING_DISPATCH',
    attempts INTEGER NOT NULL DEFAULT 0, next_at REAL NOT NULL DEFAULT 0,
    claim_token TEXT, lease_until REAL, execution_token TEXT, execution_id TEXT,
    error_code TEXT, created_at REAL NOT NULL, dispatched_at REAL, analysis_started_at REAL,
    analysis_completed_at REAL, persisted_at REAL, accepted_at REAL, superseded INTEGER NOT NULL DEFAULT 0
);
CREATE INDEX IF NOT EXISTS workflow_jobs_due ON workflow_jobs(state,next_at);
CREATE TABLE IF NOT EXISTS workflow_attempts (
    id INTEGER PRIMARY KEY, package_id TEXT NOT NULL REFERENCES workflow_jobs,
    occurred_at REAL NOT NULL, phase TEXT NOT NULL, code TEXT NOT NULL, latency_ms REAL NOT NULL
);
CREATE TABLE IF NOT EXISTS workflow_results (
    job_id TEXT PRIMARY KEY REFERENCES workflow_jobs(job_id), package_id TEXT UNIQUE NOT NULL,
    detection_event_id TEXT NOT NULL, trace_id TEXT NOT NULL, trace_version INTEGER NOT NULL,
    incident_correlation_key TEXT NOT NULL, context_payload_sha256 TEXT NOT NULL,
    response_sha256 TEXT NOT NULL, evidence_event_ids TEXT NOT NULL, validation_status TEXT NOT NULL,
    document TEXT NOT NULL, persisted_at REAL NOT NULL
);
CREATE TABLE IF NOT EXISTS workflow_status (
    id INTEGER PRIMARY KEY CHECK(id=1), state TEXT NOT NULL, heartbeat REAL NOT NULL
);
CREATE TRIGGER IF NOT EXISTS enqueue_workflow_package AFTER UPDATE OF state ON context_jobs
WHEN NEW.state='READY_FOR_ANALYSIS' AND OLD.state<>NEW.state
BEGIN
    INSERT INTO workflow_jobs(package_id,trace_id,trace_version,created_at)
    SELECT package_id,trace_id,trace_version,unixepoch('now') FROM context_packages WHERE event_id=NEW.event_id
    ON CONFLICT DO NOTHING;
END;
CREATE VIEW IF NOT EXISTS workflow_incident_handoff AS
SELECT r.*, j.execution_id AS workflow_execution_id, j.accepted_at, j.dispatched_at,
       j.analysis_started_at,j.analysis_completed_at,j.attempts AS attempt_count,
       CASE WHEN j.superseded=1 OR q.package_id IS NULL THEN 1 ELSE 0 END AS superseded
FROM workflow_results r JOIN workflow_jobs j ON j.job_id=r.job_id
LEFT JOIN analysis_readiness_queue q ON q.package_id=r.package_id;
