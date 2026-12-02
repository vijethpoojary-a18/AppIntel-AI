import pandas as pd
import requests
from pathlib import Path
import time

# Load the application dataset
input_file = Path("data/apps.csv")
output_file = Path("data/research_results.csv")

apps = pd.read_csv(input_file)

results = []

print("AppIntel AI - Documentation URL Validator")
print("-" * 45)

for index, app in apps.iterrows():

    app_name = app["app_name"]
    documentation_url = app["documentation_url"]

    print(f"Checking {index + 1}/{len(apps)}: {app_name}")

    try:
        response = requests.get(
            documentation_url,
            timeout=10,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        status = response.status_code

        if response.ok:
            result = "Reachable"
        else:
            result = "HTTP Error"

    except requests.exceptions.RequestException as error:
        status = None
        result = "Connection Error"

    results.append({
        "app_name": app_name,
        "category": app["category"],
        "documentation_url": documentation_url,
        "http_status": status,
        "url_check": result
    })

    time.sleep(0.5)

# Save the results
results_df = pd.DataFrame(results)
results_df.to_csv(output_file, index=False)

print("\nURL validation completed!")
print(f"Total apps checked: {len(results_df)}")
print(f"Results saved to: {output_file}")

print("\nURL Check Summary:")
print(results_df["url_check"].value_counts())
