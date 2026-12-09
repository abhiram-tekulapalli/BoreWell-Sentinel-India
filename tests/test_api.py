"""Contract tests for the BoreWell Sentinel API.

The suite loads the real register CSVs once through the application
lifespan, so it also guards the startup validation in data_service.
"""
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

APP_DIR = Path(__file__).resolve().parents[1] / "app"
sys.path.insert(0, str(APP_DIR))

from backend.config import DATASET_LOCATION_COUNT  # noqa: E402
from backend.main import app  # noqa: E402


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as test_client:
        yield test_client


def test_root_reports_version(client):
    body = client.get("/").json()
    assert body["project"] == "BoreWell Sentinel India"
    assert body["docs"] == "/docs"


def test_health_reports_ready_and_model_not_served(client):
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "healthy"
    assert body["data_ready"] is True
    assert body["model_status"] in {"not_loaded", "bundle_present_not_served"}


def test_health_returns_503_before_data_loads():
    from backend import main as main_module

    previous = getattr(app.state, "data_ready", None)
    app.state.data_ready = False

    try:
        response = TestClient(main_module.app).get("/health")
    finally:
        app.state.data_ready = previous

    assert response.status_code == 503
    assert response.json()["detail"]["status"] == "starting"


def test_dashboard_summary_matches_dataset_size(client):
    body = client.get("/api/v1/dashboard/summary").json()
    assert body["total_locations"] == DATASET_LOCATION_COUNT
    assert sum(body["priority_tiers"].values()) == DATASET_LOCATION_COUNT


def test_states_endpoint_respects_limit(client):
    rows = client.get("/api/v1/dashboard/states", params={"limit": 5}).json()
    assert 0 < len(rows["states"]) <= 5
    assert {"State", "Locations"} <= set(rows["states"][0])


def test_sites_search_and_pagination(client):
    body = client.get(
        "/api/v1/sites", params={"limit": 3, "offset": 0}
    ).json()
    assert len(body["sites"]) == 3
    assert body["total"] == DATASET_LOCATION_COUNT


def test_unknown_site_returns_404(client):
    response = client.get("/api/v1/sites/does-not-exist")
    assert response.status_code == 404


def test_invalid_tier_is_rejected(client):
    response = client.get("/api/v1/map/sites", params={"tier": "P9"})
    assert response.status_code == 422


def test_coordinate_groups_pagination(client):
    full = client.get("/api/v1/map/coordinate-groups").json()
    first = client.get(
        "/api/v1/map/coordinate-groups", params={"limit": 5}
    ).json()
    second = client.get(
        "/api/v1/map/coordinate-groups", params={"limit": 5, "offset": 5}
    ).json()

    assert first["limit"] == 5 and first["offset"] == 0
    assert len(first["groups"]) == 5
    assert first["returned_groups"] == 5
    # Pagination changes the slice, not the reported totals.
    assert first["coordinate_groups"] == full["coordinate_groups"]
    assert first["filtered_locations"] == full["filtered_locations"]
    assert first["groups"][0] == full["groups"][0]
    assert second["groups"][0] == full["groups"][5]
    # Same point must not appear twice across the pages.
    assert {
        (g["Latitude"], g["Longitude"]) for g in first["groups"]
    }.isdisjoint({(g["Latitude"], g["Longitude"]) for g in second["groups"]})


def test_coordinate_groups_pagination_rejects_bad_bounds(client):
    assert client.get(
        "/api/v1/map/coordinate-groups", params={"limit": 0}
    ).status_code == 422
    assert client.get(
        "/api/v1/map/coordinate-groups", params={"limit": 5001}
    ).status_code == 422
    assert client.get(
        "/api/v1/map/coordinate-groups", params={"offset": -1}
    ).status_code == 422


def test_coordinate_groups_carry_override_map_state(client):
    body = client.get(
        "/api/v1/map/coordinate-groups",
        params={"state": "andhra pradesh", "tier": "P1"}
    ).json()
    assert body["coordinate_groups"] > 0
    group = body["groups"][0]
    assert {"Latitude", "Longitude", "State", "states"} <= set(group)
    # The Andhra Pradesh override applies to display only: source states stay.
    assert group["State"] == "andhra pradesh"
    assert client.get(
        "/api/v1/map/coordinate-groups", params={"state": "atlantis"}
    ).json()["coordinate_groups"] == 0
