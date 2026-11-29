"""Publish an atomic read projection for the existing incident dashboard."""

import json


def publish(db, incident):
    context_row = db.execute("SELECT document FROM incident_revisions WHERE incident_id=? AND kind='CONTEXT' "
                             "AND source_id=?", (incident.incident_id, incident.latest_context_package_id)).fetchone()
    analysis_row = db.execute("SELECT document FROM incident_revisions WHERE incident_id=? AND kind='ANALYSIS' "
                              "AND source_id=?", (incident.incident_id, incident.latest_analysis_job_id)).fetchone()
    revision = json.loads(analysis_row[0]) if analysis_row else {}
    analysis = revision.get("result", {}).get("analysis")
    state = {"ANALYZED": "COMPLETED", "NEEDS_REVIEW": "VALIDATION_FAILED",
             "ANALYSIS_FAILED": "PROVIDER_UNAVAILABLE", "OUTCOME_UNKNOWN": "TIMEOUT"}.get(
                 incident.analysis_status, incident.analysis_status)
    result = {"incident_id": incident.incident_id, "trace_id": incident.trace_id, "trigger_type": "detection",
              "analysis_mode": "cross_service", "selected_service": None,
              "provider_type": incident.analysis_provider, "model_name": analysis.get("model_name") if analysis else None,
              "context_completeness": incident.context_completeness,
              "evidence_validation_status": incident.evidence_validation_status,
              "created_at": incident.created_at.isoformat(), "analysis_status": state,
              "pipeline_analysis_status": incident.analysis_status, "analysis_error_code": incident.last_error_code,
              "review_required": True, "notification_status": "NOT_CONFIGURED",
              "report": None, "processing_time_ms": analysis.get("processing_time_ms") if analysis else None,
              "detection_source": incident.detection_source, "matched_rules": incident.matched_rules}
    if analysis:
        result.update(prompt_version=analysis["prompt_version"], token_usage=analysis["token_usage"],
                      report={**analysis, "evidence_event_ids": analysis["input_event_ids"]})
    key = "managed-" + incident.incident_id
    db.execute("INSERT INTO incidents VALUES (?,?,?,?,?,NULL) ON CONFLICT(request_digest) "
               "DO UPDATE SET result=excluded.result",
               (key, key, incident.incident_id, incident.created_at.timestamp(), json.dumps(result)))
    if context_row:
        context = json.loads(context_row[0])
        db.execute("INSERT INTO incident_views(incident_id, context) VALUES (?,?) "
                   "ON CONFLICT(incident_id) DO UPDATE SET context=excluded.context",
                   (incident.incident_id, json.dumps({"events": context["events"],
                    "completeness_status": context["context_completeness"]})))
