import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

apps_file = BASE_DIR / "data" / "apps.csv"
evidence_file = BASE_DIR / "data" / "evidence_analysis.csv"
output_file = BASE_DIR / "data" / "app_insights.csv"


# Load datasets
apps = pd.read_csv(apps_file)
evidence = pd.read_csv(evidence_file).fillna("")


# Identify actual keyword signals
def has_signal(value):
    value = str(value).strip().lower()
    return value not in ["", "not found", "none", "nan"]


evidence["api_found"] = evidence["api_evidence"].apply(has_signal)
evidence["auth_found"] = evidence["authentication_evidence"].apply(has_signal)
evidence["mcp_found"] = evidence["mcp_evidence"].apply(has_signal)

evidence["official_domain_found"] = (
    evidence["official_domain_match"].astype(str).str.lower() == "true"
)


# Summarize evidence for each application
app_summary = evidence.groupby("app_name").agg(
    api_keyword_signal=("api_found", "any"),
    auth_keyword_signal=("auth_found", "any"),
    mcp_keyword_signal=("mcp_found", "any"),
    official_domain_match=("official_domain_found", "any"),
    evidence_records=("evidence_url", "count")
).reset_index()


# Include all 100 applications
result = apps.merge(app_summary, on="app_name", how="left")

signal_columns = [
    "api_keyword_signal",
    "auth_keyword_signal",
    "mcp_keyword_signal",
    "official_domain_match"
]

result[signal_columns] = (
    result[signal_columns].fillna(False).astype(bool)
)
result["evidence_records"] = result["evidence_records"].fillna(0).astype(int)


# Identify applications needing further research
result["research_priority"] = result.apply(
    lambda row:
        "High" if not row["api_keyword_signal"]
        else "Medium" if not row["auth_keyword_signal"] or not row["mcp_keyword_signal"]
        else "Low",
    axis=1
)

# Save application-level report
result.to_csv(output_file, index=False)


# Display summary
print("\nAPPLICATION-LEVEL INSIGHTS")
print("=" * 65)

print("Total applications:", len(result))
print("Applications with API keyword signals:", result["api_keyword_signal"].sum())
print("Applications with authentication keyword signals:", result["auth_keyword_signal"].sum())
print("Applications with MCP keyword signals:", result["mcp_keyword_signal"].sum())
print(
    "Applications with no API keyword signals:",
    result["api_keyword_signal"].eq(False).sum()
)
print("\nAPPLICATIONS REQUIRING HIGH PRIORITY RESEARCH")
print("-" * 65)

high_priority = result[result["research_priority"] == "High"]

if high_priority.empty:
    print("No applications identified.")
else:
    print(high_priority[["app_name", "category", "evidence_records"]].to_string(index=False))

print("\nSaved report:", output_file)

print("\nNote: Keyword signals are not proof of actual API, authentication, or MCP support.")