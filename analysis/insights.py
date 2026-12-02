import pandas as pd
import re
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "research_results.csv"
OUTPUT_FILE = BASE_DIR / "data" / "app_analysis.csv"


def find_signal(text, keywords):
    """Find possible evidence signals in documentation text."""

    text = str(text).lower()

    for keyword in keywords:
        if keyword in text:
            return keyword

    return "Not found"


def analyse_app(row):

    text = " ".join([
        str(row.get("page_title", "")),
        str(row.get("meta_description", "")),
        str(row.get("page_preview", ""))
    ])

    api_signal = find_signal(text, [
        "api documentation",
        "api reference",
        "developer api",
        "rest api",
        "graphql api"
    ])

    auth_signal = find_signal(text, [
        "oauth 2.0",
        "oauth",
        "api key",
        "access token",
        "authentication"
    ])

    mcp_signal = find_signal(text, [
        "model context protocol",
        "mcp server",
        "mcp integration"
    ])

    return {
        "app_name": row["app_name"],
        "category": row["category"],
        "documentation_url": row["documentation_url"],
        "api_signal": api_signal,
        "authentication_signal": auth_signal,
        "mcp_signal": mcp_signal,
        "research_status": "Needs verification"
    }


def main():

    print("AppIntel AI - Analysis Engine")
    print("-" * 40)

    if not INPUT_FILE.exists():
        print("Error: Research results file not found.")
        return

    df = pd.read_csv(INPUT_FILE)

    results = []

    for index, row in df.iterrows():

        print(f"Analysing {index + 1}/{len(df)}: {row['app_name']}")

        result = analyse_app(row)
        results.append(result)

    results_df = pd.DataFrame(results)

    results_df.to_csv(OUTPUT_FILE, index=False)

    print("\nAnalysis completed!")
    print(f"Applications analysed: {len(results_df)}")
    print(f"Results saved to: {OUTPUT_FILE}")

    print("\nMCP signal summary:")
    print(results_df["mcp_signal"].value_counts())


if __name__ == "__main__":
    main()
