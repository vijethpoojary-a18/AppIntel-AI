from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset paths
APPS_FILE = BASE_DIR / "data" / "apps.csv"
RESULTS_FILE = BASE_DIR / "data" / "research_results.csv"
ANALYSIS_FILE = BASE_DIR / "data" / "app_analysis.csv"

# Request settings
REQUEST_TIMEOUT = 15
REQUEST_DELAY = 0.5

# Project settings
PROJECT_NAME = "AppIntel AI"
TOTAL_APPS = 100
