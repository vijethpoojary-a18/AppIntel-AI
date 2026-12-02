import pandas as pd

# Load application analysis
df = pd.read_csv("data/app_analysis.csv")

print("\nAPPINTEL AI - RESEARCH SUMMARY")
print("=" * 40)

print("\nTotal applications:", len(df))

print("\nApplications by category:")
print(df["category"].value_counts().to_string())

print("\nAPI detection signals:")
print(df["api_signal"].value_counts().to_string())

print("\nAuthentication signals:")
print(df["authentication_signal"].value_counts().to_string())

print("\nMCP detection signals:")
print(df["mcp_signal"].value_counts().to_string())

# Save category summary
summary = df.groupby("category").size().reset_index(name="total_apps")

summary.to_csv("data/category_summary.csv", index=False)

print("\nCategory summary saved successfully!")