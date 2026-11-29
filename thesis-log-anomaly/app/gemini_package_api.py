"""Bound package analysis with a durable generation budget and restart-safe claims."""

import asyncio
import logging
import os
import sqlite3
from contextlib import closing
from datetime import datetime, timezone
from time import perf_counter
from uuid import uuid4

from app.llm_analysis import CONFIG_ID, PROMPT_VERSION, IncidentAnalysis, validate_model
from app.llm_provider import GeminiProvider, ProviderFailure
from app.mock_analysis_api import create_app
from app.workflow_config import Settings
from app.workflow_gemini import GeminiAnalysisResult, observations, prepared_context
from app.workflow_models import Binding

LOG = logging.getLogger("uvicorn.error")


class GenerationBudget:
    def __init__(self, path, run_id, maximum, expires):
        if not run_id or not 1 <= maximum <= 50 or expires.tzinfo is None:
            raise ValueError("Invalid Gemini run budget")
        self.path, self.run_id, self.maximum, self.expires = path, run_id, maximum, expires
        with closing(sqlite3.connect(path)) as db, db:
            db.execute("""CREATE TABLE IF NOT EXISTS gemini_generation_attempts (
                job_id TEXT PRIMARY KEY, run_id TEXT NOT NULL, started_at TEXT NOT NULL)""")

    def claim(self, job_id):
        now = datetime.now(timezone.utc)
        if now >= self.expires:
            raise ProviderFailure("GEMINI_RUN_EXPIRED", 503)
        with closing(sqlite3.connect(self.path, timeout=5)) as db, db:
            db.execute("BEGIN IMMEDIATE")
            count = db.execute("SELECT count(*) FROM gemini_generation_attempts WHERE run_id=?",
                               (self.run_id,)).fetchone()[0]
            if count >= self.maximum:
                raise ProviderFailure("GEMINI_RUN_BUDGET_EXHAUSTED", 503)
            db.execute("INSERT INTO gemini_generation_attempts VALUES (?,?,?)",
                       (job_id, self.run_id, now.isoformat()))


def create_gemini_app(settings=None, provider=None, budget=None):
    settings = settings or Settings.from_env()
    if settings.analysis_provider != "gemini" or not settings.external_allowed:
        raise ValueError("Explicit Gemini workflow configuration required")
    if provider is None:
        provider = GeminiProvider(os.environ["GEMINI_API_KEY"], GeminiProvider.free_tier_model,
                                  2400, "", timeout_ms=40000)
    budget = budget or GenerationBudget(settings.storage_path, os.environ["WORKFLOW_GEMINI_RUN_ID"],
                                       int(os.getenv("WORKFLOW_GEMINI_MAX_CALLS", "6")),
                                       datetime.fromisoformat(os.environ["WORKFLOW_GEMINI_EXPIRES_UTC"]))

    async def analyze(envelope):
        source = prepared_context(envelope)
        budget.claim(envelope.analysis_job_id)
        started = perf_counter()
        response = await asyncio.to_thread(provider.generate, source)
        try:
            report, warnings = validate_model(response.body, source)
        except ValueError as exc:
            # Only validation categories are logged. Model text remains outside logs.
            LOG.warning("package_analysis_validation_failed job=%s category=%s",
                        envelope.analysis_job_id, type(exc).__name__)
            raise
        full = IncidentAnalysis(
            **report.model_dump(), analysis_id=uuid4().hex, trace_id=envelope.trace_id,
            analysis_mode="cross_service", selected_service=None, model_name=response.model,
            configured_model=provider.model, provider="gemini", provider_response_status=response.status,
            prompt_version=PROMPT_VERSION, analysis_config_id=CONFIG_ID, context_completeness=source.completeness,
            input_event_ids=list(source.events), omitted_event_ids=source.omitted,
            omitted_event_count=len(source.omitted), redacted_event_count=source.redacted,
            validation_status="FACTS_CHECKED_HYPOTHESES_UNVERIFIED" if report.hypotheses or report.evidence
                              or report.suspected_root_cause else "FACTS_CHECKED",
            validation_warnings=warnings, token_usage=response.usage,
            processing_time_ms=round((perf_counter() - started) * 1000, 3),
        )
        return GeminiAnalysisResult(**envelope.model_dump(include=set(Binding.model_fields)),
                                    analysis_status=full.analysis_status,
                                    observations=observations(envelope, set(source.events)), analysis=full)

    return create_app(settings, analyze=analyze)


app = create_gemini_app() if os.getenv("WORKFLOW_ANALYSIS_PROVIDER") == "gemini" else None
