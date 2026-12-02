import pandas as pd

# Load automated research and manual verification
automated = pd.read_csv("data/app_analysis.csv")
verified = pd.read_csv("data/verification_sample.csv")

# Select applications available in both files
comparison = automated.merge(
    verified,
    on="app_name",
    suffixes=("_auto", "_manual")
)

# Compare API detection with manual verification
comparison["api_match"] = (
    (comparison["api_signal_auto"].fillna("").str.lower() != "not found")
    == (comparison["verified_api"].fillna("").str.lower() == "yes")
)

# Display evaluation
print("Applications compared:", len(comparison))
print("API matches:", comparison["api_match"].sum())

if len(comparison) > 0:
    score = comparison["api_match"].mean() * 100
    print(f"API agreement score: {score:.2f}%")

# Save comparison
comparison.to_csv("data/evaluation_results.csv", index=False)

print("Evaluation saved to data/evaluation_results.csv")