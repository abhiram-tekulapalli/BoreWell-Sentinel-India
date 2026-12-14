import os
from pathlib import Path

# Repo root by default. On a host where only app/ is deployed (e.g. a
# serverless or container build with the bundle copied to /srv/app), set
# BOREWELL_DATA_ROOT to the directory that contains reports/.
PROJECT_ROOT = Path(
    os.getenv("BOREWELL_DATA_ROOT", "").strip()
    or Path(__file__).resolve().parents[2]
)

REPORTS_DIR = PROJECT_ROOT / "reports"

if not REPORTS_DIR.is_dir():
    # Fall back to the bundle shipped inside the app directory.
    _bundled = Path(__file__).resolve().parents[1] / "reports"
    if _bundled.is_dir():
        PROJECT_ROOT = _bundled.parent
        REPORTS_DIR = _bundled

PHASE7_DIR = REPORTS_DIR / "temporal_analysis" / "phase_7"
PHASE8_DIR = REPORTS_DIR / "testing_prioritization" / "phase_8"
PHASE9_DIR = REPORTS_DIR / "model_evaluation" / "phase_9"

MODEL_DIR = PROJECT_ROOT / "models" / "phase_6"

SITE_PRIORITY_PATH = (
    PHASE8_DIR / "phase8_site_priority_register.csv"
)

SITE_ACTION_PATH = (
    PHASE8_DIR / "phase8_site_action_register.csv"
)

PARAMETER_ACTION_PATH = (
    PHASE8_DIR / "phase8_parameter_action_register.csv"
)

TRACE_ALERT_PATH = (
    PHASE8_DIR / "phase8_sparse_trace_alert_register.csv"
)

TEMPORAL_TRENDS_PATH = (
    PHASE7_DIR / "phase7_location_trends_may_only.csv"
)

MODEL_BUNDLE_PATH = (
    MODEL_DIR / "phase6_model_bundle.joblib"
)

AP_MAP_OVERRIDES_PATH = (
    REPORTS_DIR / "map_quality" / "phase10_andhra_pradesh_map_overrides.csv"
)

APP_VERSION = "0.1.0"


def _env_int(name, default):
    raw = os.getenv(name)

    if raw is None or not raw.strip():
        return default

    try:
        value = int(raw)
    except ValueError as exc:
        raise ValueError(f"{name} must be an integer, got {raw!r}") from exc

    if value <= 0:
        raise ValueError(f"{name} must be positive, got {value}")

    return value


# Exact-count assertions are configurable so a refreshed dataset does not
# fail the whole API at startup without an explicit choice.
DATASET_LOCATION_COUNT = _env_int("DATASET_LOCATION_COUNT", 24199)
PARAMETERS_PER_LOCATION = _env_int("PARAMETERS_PER_LOCATION", 8)
ALLOWED_ORIGINS = [
    origin.strip()
    for origin in os.getenv(
        "ALLOWED_ORIGINS",
        "http://localhost:5173,http://127.0.0.1:5173"
    ).split(",")
    if origin.strip()
] or ["*"]
