from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[1]

BASE_URL = "https://dummyjson.com"

DEFAULT_TIMEOUT = 10
MAX_RESPONSE_TIME_MS = 5000
REPORTS_DIR = ROOT_DIR / "reports"
LOGS_DIR = ROOT_DIR / "logs"
TEST_DATA_DIR = ROOT_DIR / "test_data"
SCHEMAS_DIR = ROOT_DIR / "schemas"

REPORTS_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)