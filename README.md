# AppIntel AI — Automated API Research & Discovery Agent

AppIntel AI is a Python-based research automation project designed to collect application documentation, extract useful information, and identify API, authentication, and Model Context Protocol (MCP) signals across 100 applications.

The project includes a research pipeline, keyword-based analysis, manual verification workflow, evaluation script, and interactive HTML dashboard.

## Project Overview

- **Applications researched:** 100
- **Categories covered:** 10
- **Programming language:** Python
- **Dashboard:** HTML, CSS, JavaScript
- **Data analysis:** Pandas
- **Web extraction:** Requests and BeautifulSoup

## Key Features

- Researches documentation URLs for 100 applications.
- Checks documentation URL accessibility.
- Extracts page titles, descriptions, and text previews.
- Detects API-related keywords.
- Identifies authentication-related signals.
- Detects MCP-related keywords.
- Supports manual verification of research findings.
- Evaluates API signal agreement against a manually reviewed sample.
- Generates an interactive dashboard.
- Provides searchable application records and category filters.

## Project Architecture

```text
AppIntel-AI/
│
├── agent/
│   ├── research_agent.py
│   ├── extraction.py
│   └── verification.py
│
├── analysis/
│   ├── insights.py
│   ├── evaluate.py
│   └── report.py
│
├── config/
│   └── settings.py
│
├── dashboard/
│   ├── generate_dashboard.py
│   └── index.html
│
├── data/
│   ├── apps.csv
│   ├── research_results.csv
│   ├── app_analysis.csv
│   ├── verification_sample.csv
│   └── evaluation_results.csv
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data processing and analysis |
| Requests | Website accessibility checks |
| BeautifulSoup | HTML content extraction |
| HTML | Dashboard structure |
| CSS | Dashboard styling |
| JavaScript | Search and filtering |
| Git | Version control |

## Research Categories

The project covers ten categories:

1. CRM and Sales
2. Support and Helpdesk
3. Communications and Messaging
4. Marketing and Advertising
5. Ecommerce
6. Data and SEO
7. Developer and Infrastructure
8. Productivity
9. Finance and Fintech
10. AI and Media

Each category contains ten applications.

## Research Methodology

The research pipeline follows these stages:

1. Load the 100-application dataset.
2. Check documentation URL accessibility.
3. Extract page titles, metadata, and text previews.
4. Identify API, authentication, and MCP keyword signals.
5. Select applications for manual verification.
6. Compare automated API signals with manually verified API availability.
7. Generate research summaries and dashboard data.

## Preliminary Evaluation

A sample of ten applications was manually reviewed.

| Metric | Result |
|---|---:|
| Applications reviewed | 10 |
| API signal matches | 9 |
| API signal agreement | 90% |

This is a preliminary agreement score for the manually reviewed sample, not a measurement of overall accuracy across all 100 applications.

## Important Limitations

- The current detection engine uses keyword-based rules rather than an LLM.
- A missing keyword does not mean an application lacks an API, authentication method, or MCP server.
- Some websites block automated requests.
- Extracted content may be incomplete, especially on JavaScript-heavy documentation sites.
- Research findings require evidence-based manual verification.
- The current implementation does not yet include a live Composio SDK integration.

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate into the project:

```bash
cd AppIntel-AI
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run the Project

Run the research pipeline:

```bash
python main.py
python -m agent.research_agent
python -m agent.extraction
python -m analysis.insights
python -m analysis.report
```

Generate the dashboard:

```bash
python -m dashboard.generate_dashboard
```

Open the dashboard:

```powershell
start dashboard/index.html
```

Run the preliminary evaluation:

```bash
python -m analysis.evaluate
```

## Dashboard

The interactive dashboard displays:

- Total applications researched.
- Number of research categories.
- API detection signals.
- Authentication detection signals.
- MCP detection signals.
- Category distribution.
- Searchable application records.
- Category and API filters.

## Future Improvements

- Integrate an LLM-powered research agent.
- Integrate the Composio SDK and MCP tools.
- Improve documentation crawling and evidence extraction.
- Add structured authentication and API-surface classification.
- Expand manual verification and evaluation.
- Deploy the dashboard publicly.

---

**AppIntel AI**  
Automated API Research & Discovery