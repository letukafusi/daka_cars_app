from pathlib import Path

BASE = Path(__file__).parent
DATA = BASE / "data"

# SQLite database (cleaned data, built with your notebook)
DB_PATH = DATA / "Cars.db"

# One table per data source (names used in the notebook)
TABLES = {"Dakar-Auto": "Dakar_Auto_TABLE", "Gaaraas": "Garage_TABLE"}

# Raw (uncleaned) CSV files exported with the Web Scraper Chrome extension
RAW_FILES = {
    "Dakar-Auto": DATA / "dakar_auto_raw.csv",
    "Gaaraas": DATA / "gaaraas_raw.csv",
}

# Evaluation forms
KOBO_URL = "https://ee.kobotoolbox.org/x/oimZTJSi"
GFORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSfzl2a96N8vptQrEj90M38ujpAxKqQFb5QJCvVbRmVB2xTPFg/viewform?usp=publish-editor"


def resolve(path):
    """Return the raw file even if its name has stray spaces/dots (e.g. ' dakar_auto_raw.csv.')."""
    if path.exists():
        return path
    for p in DATA.glob("*"):
        n = p.name.strip().lower()
        if path.stem.lower() in n and ".csv" in n:
            return p
    return path
