import asyncio
import csv
import json

from agent.composio_client import composio_session


# Search for API documentation of an application
async def search_api_documentation(session, app_name):

    query = f"{app_name} official API documentation developer API"

    try:
        result = await session.call_tool(
            "COMPOSIO_MULTI_EXECUTE_TOOL",
            {
                "tools": [
                    {
                        "tool_slug": "SEARCH1API_SEARCH_WEB",
                        "arguments": {
                            "requests": [
                                {
                                    "query": query,
                                    "max_results": 5
                                }
                            ]
                        }
                    }
                ],
                "thought": f"Finding API documentation for {app_name}.",
                "sync_response_to_workbench": False,
                "current_step": "SEARCHING_API_DOCUMENTATION",
                "current_step_metric": "1/1 searches"
            }
        )

        if result.is_error:
            raise RuntimeError("Search execution failed.")

        response_text = result.content[0].text
        response_data = json.loads(response_text)

        search_results = (
            response_data["data"]["results"][0]
            ["response"]["data"]["results"]
        )

        extracted_results = []

        for item in search_results:

            for page in item["data"]["results"]:

                extracted_results.append({
                    "app_name": app_name,
                    "title": page.get("title"),
                    "url": page.get("link"),
                    "description": page.get("snippet")
                })

        return extracted_results

    except Exception as error:

        print(f"Error researching {app_name}: {error}")

        return []


# Research all 100 applications
async def research_all_apps():

    input_file = "data/apps.csv"
    output_file = "data/api_search_results_100.csv"

    # Read applications from CSV
    with open(input_file, "r", encoding="utf-8") as file:

        apps = list(csv.DictReader(file))

    fieldnames = [
        "app_name",
        "title",
        "url",
        "description"
    ]

    completed = 0
    total_results = 0
    failed_apps = []

    # Create output CSV with headers
    with open(output_file, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

    # Connect to Composio MCP
    async with composio_session() as session:

        for index, app in enumerate(apps, start=1):

            app_name = app["app_name"]

            print(
                f"\n[{index}/{len(apps)}] "
                f"Researching {app_name}..."
            )

            results = await search_api_documentation(
                session,
                app_name
            )

            # Save results immediately after each application
            with open(
                output_file,
                "a",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.DictWriter(
                    file,
                    fieldnames=fieldnames
                )

                writer.writerows(results)

            completed += 1
            total_results += len(results)

            if results:
                print(f"Saved {len(results)} results for {app_name}.")
            else:
                failed_apps.append(app_name)
                print(f"No results collected for {app_name}.")

            # Delay between searches
            await asyncio.sleep(2)

    # Final report
    print("\n========== RESEARCH COMPLETED ==========")

    print(f"Applications processed: {completed}")
    print(f"Total search results: {total_results}")
    print(f"Applications without results: {len(failed_apps)}")

    if failed_apps:
        print("\nApplications requiring review:")

        for app in failed_apps:
            print("-", app)

    print(f"\nOutput file: {output_file}")


# Run the research pipeline
if __name__ == "__main__":

    asyncio.run(research_all_apps())