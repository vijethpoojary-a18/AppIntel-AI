import pandas as pd
import json
from pathlib import Path

# Load research data
df = pd.read_csv("data/app_analysis.csv").fillna("")

# Prepare dashboard data
applications = df.to_dict(orient="records")

category_counts = df["category"].value_counts().to_dict()

api_count = (df["api_signal"] != "Not found").sum()
auth_count = (df["authentication_signal"] != "Not found").sum()
mcp_count = (df["mcp_signal"] != "Not found").sum()

# Convert data into JSON
app_json = json.dumps(applications)
category_json = json.dumps(category_counts)

# Dashboard HTML
html = """
<!DOCTYPE html>
<html>
<head>
<title>AppIntel AI Dashboard</title>

<style>
body {
    font-family: Arial, sans-serif;
    background: #f4f6fb;
    margin: 0;
    padding: 25px;
    color: #222;
}

header {
    background: #172554;
    color: white;
    padding: 25px;
    border-radius: 12px;
}

.cards {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
    gap: 15px;
    margin: 25px 0;
}

.card {
    background: white;
    padding: 22px;
    border-radius: 10px;
    box-shadow: 0 2px 8px #ddd;
}

.card h2 {
    color: #2563eb;
    font-size: 30px;
}

section {
    background: white;
    padding: 22px;
    border-radius: 10px;
    margin-bottom: 22px;
}

input, select {
    padding: 12px;
    margin: 8px 5px 15px 0;
    border: 1px solid #ccc;
    border-radius: 6px;
}

table {
    width: 100%;
    border-collapse: collapse;
}

th, td {
    padding: 12px;
    border-bottom: 1px solid #eee;
    text-align: left;
}

th {
    background: #172554;
    color: white;
}

tr:hover {
    background: #f1f5f9;
}

.bar {
    background: #2563eb;
    height: 12px;
    border-radius: 5px;
    margin: 8px 0 15px;
}

.note {
    color: #666;
    font-size: 13px;
}

.table-container {
    overflow-x: auto;
}
</style>
</head>

<body>

<header>
<h1>AppIntel AI</h1>
<p>Automated API Research and Discovery Dashboard</p>
<p>Research coverage: 100 applications across 10 categories</p>
</header>

<div class="cards">
<div class="card">
<h3>Total Applications</h3>
<h2 id="total"></h2>
</div>

<div class="card">
<h3>Categories</h3>
<h2 id="categories"></h2>
</div>

<div class="card">
<h3>API Signals</h3>
<h2 id="api"></h2>
</div>

<div class="card">
<h3>Authentication Signals</h3>
<h2 id="auth"></h2>
</div>

<div class="card">
<h3>MCP Signals</h3>
<h2 id="mcp"></h2>
</div>
</div>

<section>
<h2>Category Distribution</h2>
<div id="categoryChart"></div>
</section>

<section>
<h2>Research Results</h2>

<input
    type="text"
    id="search"
    placeholder="Search applications..."
    onkeyup="filterTable()"
>

<select id="categoryFilter" onchange="filterTable()">
<option value="">All Categories</option>
</select>

<select id="apiFilter" onchange="filterTable()">
<option value="">All API Signals</option>
<option value="Detected">API Signal Detected</option>
<option value="Not found">API Signal Not Found</option>
</select>

<div class="table-container">
<table>
<thead>
<tr>
<th>Application</th>
<th>Category</th>
<th>API Signal</th>
<th>Authentication</th>
<th>MCP Signal</th>
</tr>
</thead>

<tbody id="appTable"></tbody>
</table>
</div>

<p class="note">
Search and filters display the extracted research signals.
</p>
</section>

<section>
<h3>Research Methodology</h3>
<p>
AppIntel AI collects application documentation, extracts page
information, and identifies API, authentication and MCP-related
keywords. A sample of 10 applications is also manually reviewed.
</p>

<p class="note">
A missing keyword is not proof that a feature is unavailable.
All detected signals require evidence-based verification.
</p>
</section>

<script>

const apps = APP_DATA;
const categories = CATEGORY_DATA;

const apiCount = API_COUNT;
const authCount = AUTH_COUNT;
const mcpCount = MCP_COUNT;

document.getElementById("total").innerText = apps.length;
document.getElementById("categories").innerText =
    Object.keys(categories).length;

document.getElementById("api").innerText = apiCount;
document.getElementById("auth").innerText = authCount;
document.getElementById("mcp").innerText = mcpCount;

// Category chart
const chart = document.getElementById("categoryChart");

for (const [name, count] of Object.entries(categories)) {
    const percentage = (count / apps.length) * 100;

    chart.innerHTML += `
        <p>${name} (${count})</p>
        <div class="bar" style="width:${percentage}%"></div>
    `;
}

// Category filters
const categoryFilter = document.getElementById("categoryFilter");

Object.keys(categories).forEach(category => {
    categoryFilter.innerHTML +=
        `<option value="${category}">${category}</option>`;
});

// Application table
function filterTable() {

    const search = document.getElementById("search")
        .value.toLowerCase();

    const category = categoryFilter.value;

    const apiFilter = document.getElementById("apiFilter").value;

    const table = document.getElementById("appTable");

    table.innerHTML = "";

    apps.filter(app => {

        const matchesSearch =
            app.app_name.toLowerCase().includes(search);

        const matchesCategory =
            !category || app.category === category;

        const matchesAPI =
            !apiFilter ||
            (apiFilter === "Detected"
                ? app.api_signal !== "Not found"
                : app.api_signal === "Not found");

        return matchesSearch && matchesCategory && matchesAPI;

    }).forEach(app => {

        const row = document.createElement("tr");

        [
            app.app_name,
            app.category,
            app.api_signal,
            app.authentication_signal,
            app.mcp_signal
        ].forEach(value => {

            const cell = document.createElement("td");
            cell.textContent = value;
            row.appendChild(cell);

        });

        table.appendChild(row);

    });
}

filterTable();

</script>

</body>
</html>
"""

# Insert research data
html = html.replace("APP_DATA", app_json)
html = html.replace("CATEGORY_DATA", category_json)
html = html.replace("API_COUNT", str(api_count))
html = html.replace("AUTH_COUNT", str(auth_count))
html = html.replace("MCP_COUNT", str(mcp_count))

# Save dashboard
output = Path("dashboard/index.html")
output.write_text(html, encoding="utf-8")

print("AppIntel AI dashboard generated successfully!")
print("Applications:", len(df))
print("Dashboard:", output.resolve())