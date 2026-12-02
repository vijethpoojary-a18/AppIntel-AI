import pandas as pd
import requests
from bs4 import BeautifulSoup
from pathlib import Path
import time

input_file = Path("data/research_results.csv")
output_file = Path("data/research_results.csv")

df = pd.read_csv(input_file)

print("AppIntel AI - Documentation Extractor")
print("-" * 45)

page_titles = []
descriptions = []
previews = []

for index, row in df.iterrows():

    url = row["documentation_url"]

    print(f"Extracting {index + 1}/{len(df)}: {row['app_name']}")

    try:
        response = requests.get(
            url,
            timeout=15,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        title = soup.title.get_text(strip=True) if soup.title else ""

        meta = soup.find("meta", attrs={"name": "description"})
        description = meta.get("content", "") if meta else ""

        for element in soup(["script", "style", "nav", "footer"]):
            element.decompose()

        preview = soup.get_text(" ", strip=True)[:1000]

    except requests.exceptions.RequestException:
        title = ""
        description = ""
        preview = ""

    except Exception:
        title = ""
        description = ""
        preview = ""

    page_titles.append(title)
    descriptions.append(description)
    previews.append(preview)

    time.sleep(0.5)

df["page_title"] = page_titles
df["meta_description"] = descriptions
df["page_preview"] = previews

df.to_csv(output_file, index=False)

print("\nDocumentation extraction completed!")
print(f"Total applications processed: {len(df)}")
print(f"Results saved to: {output_file}")
print(f"Pages with extracted titles: {sum(bool(x) for x in page_titles)}")
