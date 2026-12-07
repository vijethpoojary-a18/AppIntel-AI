import pandas as pd
from pathlib import Path
from urllib.parse import urlparse
import re

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "api_search_results_100.csv"
APPS_FILE = BASE_DIR / "data" / "apps.csv"
OUTPUT_FILE = BASE_DIR / "data" / "evidence_analysis.csv"


def get_domain(url):
    """Extract the domain name from a URL."""
    try:
        domain = urlparse(str(url)).netloc.lower()
        return domain.removeprefix("www.")
    except Exception:
        return ""


def find_signals(text, keywords):
    """Find matching evidence keywords."""
    text = str(text).lower()
    matches = []

    for keyword in keywords:
        if keyword in text:
            matches.append(keyword)

    return "; ".join(matches) if matches else "Not found"


def analyse_results():

    print("AppIntel AI - Improved Evidence Analyzer")
    print("-" * 45)

    if not INPUT_FILE.exists():
        print("Search results file not found!")
        return

    if not APPS_FILE.exists():
        print("Applications file not found!")
        return

    search_df = pd.read_csv(INPUT_FILE).fillna("")
    apps_df = pd.read_csv(APPS_FILE).fillna("")

    results = []

    api_keywords = [
        "api",
        "rest",
        "graphql",
        "openapi",
        "swagger"
    ]

    auth_keywords = [
        "oauth 2.0",
        "oauth",
        "api key",
        "access token",
        "authentication",
        "bearer token",
        "authorization",
        "authentication token"
    ]

    mcp_keywords = [
        "model context protocol",
        "mcp server",
        "mcp integration",
        "mcp support",
        "mcp connector",
        "mcp tools"
    ]

    for index, app in apps_df.iterrows():

        app_name = app["app_name"]
        website = get_domain(app["website"])

        print(f"Analysing {index + 1}/{len(apps_df)}: {app_name}")

        app_results = search_df[
            search_df["app_name"] == app_name
        ]

        for _, result in app_results.iterrows():

            title = str(result["title"])
            url = str(result["url"])
            description = str(result["description"])

            combined_text = (
                title + " " + description + " " + url
            ).lower()

            result_domain = get_domain(url)

            official_domain = (
                result_domain == website
                or result_domain.endswith("." + website)
            ) if website else False

            api_evidence = find_signals(
                combined_text,
                api_keywords
            )

            auth_evidence = find_signals(
                combined_text,
                auth_keywords
            )

            mcp_evidence = find_signals(
                combined_text,
                mcp_keywords
            )

            results.append({

                "app_name": app_name,
                "category": app["category"],
                "search_title": title,
                "evidence_url": url,
                "result_domain": result_domain,
                "official_domain_match": official_domain,
                "api_evidence": api_evidence,
                "authentication_evidence": auth_evidence,
                "mcp_evidence": mcp_evidence,
                "verification_status": "Needs manual verification"

            })

    results_df = pd.DataFrame(results)

    results_df.to_csv(OUTPUT_FILE, index=False)

    print("\n========== ANALYSIS COMPLETED ==========")

    print(f"Applications analysed: {len(apps_df)}")
    print(f"Evidence records analysed: {len(results_df)}")

    print(
        "Official-domain matches:",
        results_df["official_domain_match"].sum()
    )

    print(f"\nOutput saved to: {OUTPUT_FILE}")

    print("\nNote: Keyword matches are research signals, not verified capabilities.")


if __name__ == "__main__":
    analyse_results()