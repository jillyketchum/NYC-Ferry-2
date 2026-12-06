
import hashlib
from pathlib import Path

import pandas as pd
import requests

API_URL = "https://data360api.worldbank.org/data360/data"
RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"

DATASETS = {
    "FAO_CP_23014": "FAO_CP",   # food price inflation
    "FAO_CP_23013": "FAO_CP",   # food CPI
    "FAO_FS_210081": "FAO_FS",  # food insecurity
}


def download(database_id, indicator_id):
    rows = []
    while True:
        params = {"DATABASE_ID": database_id, "INDICATOR": indicator_id, "skip": len(rows)}
        response = requests.get(API_URL, params=params, timeout=60)
        response.raise_for_status()
        data = response.json()
        if not data["value"]:
            break
        rows.extend(data["value"])
        if len(rows) >= data["count"]:
            break
    if len(rows) != data["count"]:
        raise ValueError(f"{indicator_id}: expected {data['count']} rows, got {len(rows)}")
    return pd.DataFrame(rows)


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


RAW_DIR.mkdir(parents=True, exist_ok=True)
checksum_file = RAW_DIR / "checksums.sha256"

lines = []
for indicator_id, database_id in DATASETS.items():
    print("Downloading", indicator_id)
    df = download(database_id, indicator_id)
    path = RAW_DIR / f"{indicator_id}.csv"
    df.to_csv(path, index=False)
    lines.append(f"{sha256(path)}  {path.name}\n")
    print(f"  saved {len(df)} rows")

checksum_file.write_text("".join(lines))

for line in checksum_file.read_text().splitlines():
    expected, name = line.split()
    if sha256(RAW_DIR / name) != expected:
        raise ValueError(f"SHA-256 check failed for {name}")
    print("SHA-256 OK:", name)
