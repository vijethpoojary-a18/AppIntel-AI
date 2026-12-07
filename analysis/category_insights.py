import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

apps_file = BASE_DIR / "data" / "apps.csv"
evidence_file = BASE_DIR / "data" / "evidence_analysis.csv"
output_file = BASE_DIR / "data" / "category_insights.csv"

# Load datasets
apps = pd.read_csv(apps_file)
evidence = pd.read_csv(evidence_file)

# Clean missing values
evidence = evidence.fillna("")

# Convert evidence signals into True/False values
def has_signal(value):
    value = str(value).strip().lower()
    return value not in ["", "not found", "none", "nan"]

evidence["api_found"] = evidence["api_evidence"].apply(has_signal)
evidence["auth_found"] = evidence["authentication_evidence"].apply(has_signal)
evidence["mcp_found"] = evidence["mcp_evidence"].apply(has_signal)
evidence["official_domain_found"] = (
    evidence["official_domain_match"].astype(str).str.lower() == "true"
)

# Summarize evidence at application level
app_summary = evidence.groupby("app_name").agg(
    api_keyword_signal=("api_found", "any"),
    auth_keyword_signal=("auth_found", "any"),
    mcp_keyword_signal=("mcp_found", "any"),
    official_domain_match=("official_domain_found", "any"),
    evidence_records=("evidence_url", "count")
).reset_index()

# Include all 100 apps, even those without search results
app_summary = apps.merge(app_summary, on="app_name", how="left")

signal_columns = [
    "api_keyword_signal",
    "auth_keyword_signal",
    "mcp_keyword_signal",
    "official_domain_match"
]

app_summary[signal_columns] = app_summary[signal_columns].fillna(False)
app_summary["evidence_records"] = app_summary["evidence_records"].fillna(0)

# Calculate category-level insights
category_summary = app_summary.groupby("category").agg(
    total_apps=("app_name", "count"),
    apps_with_api_signals=("api_keyword_signal", "sum"),
    apps_with_auth_signals=("auth_keyword_signal", "sum"),
    apps_with_mcp_signals=("mcp_keyword_signal", "sum"),
    apps_with_domain_matches=("official_domain_match", "sum"),
    total_evidence_records=("evidence_records", "sum")
).reset_index()

# Calculate percentages
for column in [
    "apps_with_api_signals",
    "apps_with_auth_signals",
    "apps_with_mcp_signals",
    "apps_with_domain_matches"
]:
    category_summary[column + "_percentage"] = (
        category_summary[column] / category_summary["total_apps"] * 100
    ).round(1)

# Save results
category_summary.to_csv(output_file, index=False)

print("\nCATEGORY-LEVEL INSIGHTS")
print("=" * 70)
print(category_summary.to_string(index=False))
print("\nSaved to:", output_file)
print("\nNote: These are search-result keyword signals, not verified API features.")