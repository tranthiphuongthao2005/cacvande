from datetime import datetime, timedelta, timezone

import pytest
from fastapi.testclient import TestClient

from app.gemini_package_api import GenerationBudget, create_gemini_app
from app.incident_config import Settings as IncidentSettings
from app.incident_handoff import Source, Worker
from app.incident_store import IncidentStore
from app.llm_provider import MockProvider, ProviderFailure, ProviderResult
from app.scenario_incident_store import Ledger
from app.workflow_config import Settings
from app.workflow_gemini import validate_gemini_result
from app.workflow_models import parse_result
from app.workflow_store import Store
from test_monitoring_store import NOW
from test_workflow_dispatcher import TOKEN, seed, setup


def test_gemini_package_binding_replay_persistence_and_incident_projection(setup, tmp_path):
    old_settings, context, _ = setup
    settings = Settings(storage_path=old_settings.storage_path, webhook_token=TOKEN,
                        analysis_provider="gemini", external_allowed=True, timeout_seconds=55)
    workflow = Store(settings)
    workflow.install()
    destination = str(tmp_path / "incidents.sqlite")
    incident_settings = IncidentSettings(management_enabled=True, handoff_enabled=True,
        storage_path=destination, source_storage_path=settings.storage_path, api_token="pipeline-test-token-" * 3)
    source = Source(incident_settings)
    source.install()
    incidents = IncidentStore(destination, dashboard_projection=True)
    incidents.install()
    package = seed(context)
    claim, = workflow.claims(NOW)
    envelope = workflow.before_dispatch(claim, package, NOW)
    budget = GenerationBudget(settings.storage_path, "test-run", 1,
                              datetime.now(timezone.utc) + timedelta(minutes=5))

    class FakeGemini(MockProvider):
        model = "gemini-3.1-flash-lite"
        calls = 0

        def generate(self, prepared):
            self.calls += 1
            return ProviderResult(super().generate(prepared).body, self.model, None)

    provider = FakeGemini()
    headers = {"Authorization": "Bearer " + TOKEN}
    with TestClient(create_gemini_app(settings, provider, budget)) as api:
        response = api.post("/analyze/package", json=envelope.model_dump(mode="json"), headers=headers)
        assert response.status_code == 200
        result = parse_result(response.json())
        assert result.analysis_provider == "gemini" and not result.is_mock
        validate_gemini_result(envelope, result)
        assert api.post("/analyze/package", json=envelope.model_dump(mode="json"), headers=headers).json() == response.json()
        assert provider.calls == 1
        tampered = result.model_copy(update={"trace_id": "f" * 32})
        with pytest.raises(ValueError):
            validate_gemini_result(envelope, tampered)
    reopened = GenerationBudget(settings.storage_path, "test-run", 1,
                               datetime.now(timezone.utc) + timedelta(minutes=5))
    with pytest.raises(ProviderFailure):
        reopened.claim("another-job")
    worker = Worker(incident_settings, source, incidents, clock=lambda: NOW + 1)
    worker.tick()
    stored, = incidents.list({}, 10, 0)[0]
    assert stored.analysis_provider == "gemini" and stored.is_mock is False
    projection = Ledger(destination).read(stored.incident_id)
    assert projection["trigger_type"] == "detection" and projection["provider_type"] == "gemini"
    assert projection["report"]["analysis_id"] == result.analysis.analysis_id
