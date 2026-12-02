import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "app_analysis.csv"
OUTPUT_FILE = BASE_DIR / "data" / "verification_sample.csv"

# Load analysis results
df = pd.read_csv(INPUT_FILE)

# Select 10 applications for manual verification
sample = df.head(10).copy()

# Add columns for human verification
sample["verified_api"] = ""
sample["verified_authentication"] = ""
sample["verified_mcp"] = ""
sample["evidence_url"] = ""
sample["review_notes"] = ""

# Save verification sample
sample.to_csv(OUTPUT_FILE, index=False)

print("AppIntel AI - Human Verification")
print("-" * 40)
print(f"Applications selected: {len(sample)}")
print(f"Verification file: {OUTPUT_FILE}")

print("\nSelected applications:")
print(sample["app_name"].to_string(index=False))
