import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "evidence_analysis.csv"
OUTPUT_FILE = BASE_DIR / "data" / "classified_evidence.csv"


def classify_evidence(row):

    title = str(row["search_title"]).lower()
    url = str(row["evidence_url"]).lower()
    domain = str(row["result_domain"]).lower()

    official = str(row["official_domain_match"]).lower() == "true"

    # Check for MCP documentation
    if any(word in title + " " + url for word in [
        "model context protocol",
        "mcp server",
        "mcp integration"
    ]):
        return "MCP Documentation"

    # Check for API documentation
    if official and any(word in title for word in [
        "api documentation",
        "api reference",
        "web api",
        "rest api",
        "graphql api",
        "api overview",
        "api docs",
        "developer api",
        "api"
    ]):
        return "Official API Evidence"

    # Check official developer portals
    if official and any(word in title for word in [
        "developer",
        "developers",
        "documentation",
        "platform"
    ]):
        return "Official Developer Portal"

    # Check third-party API evidence
    if any(word in domain for word in [
        "postman.com",
        "github.com",
        "apis.io",
        "rollout.com"
    ]):
        return "Third-Party Technical Evidence"

    # Check authentication evidence
    if any(word in title for word in [
        "authentication",
        "oauth",
        "api key",
        "access token"
    ]):
        return "Authentication Evidence"

    return "Other Search Evidence"


def main():

    if not INPUT_FILE.exists():
        print("Evidence analysis file not found!")
        return

    df = pd.read_csv(INPUT_FILE).fillna("")

    df["evidence_classification"] = df.apply(
        classify_evidence,
        axis=1
    )

    df.to_csv(OUTPUT_FILE, index=False)

    print("\nEVIDENCE CLASSIFICATION SUMMARY")
    print("=" * 55)

    print(
        df["evidence_classification"]
        .value_counts()
        .to_string()
    )

    print("\nTotal evidence records:", len(df))

    print("\nSaved to:", OUTPUT_FILE)

    print(
        "\nNote: Classification is automated and requires "
        "manual verification."
    )


if __name__ == "__main__":
    main()