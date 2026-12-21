from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

CONFIG_FILE = PROJECT_ROOT / "config" / "config.ini"

TEST_DATA_FILE = PROJECT_ROOT / "test_data" / "login_data.json"

REPORT_DIR = PROJECT_ROOT / "reports"

SCREENSHOT_DIR = PROJECT_ROOT / "screenshots"

LOG_DIR = PROJECT_ROOT / "logs"