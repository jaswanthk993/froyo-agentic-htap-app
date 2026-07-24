# Power Your Agentic System with HTAP in AlloyDB

A multi-tool 'FroyoOS Store Manager' agent that checks allergens against federated warehouse data and places live orders against the transactional table, through a declarative tool abstraction layer.

> Part 3 of 5 in the **Agentic Data Cloud** series (Froyo franchise case study),
> adapted from the Google Cloud codelab into a standalone, runnable local project.
> Original codelab: [Session 03: Power Your Agentic System with HTAP in AlloyDB](https://codelabs.developers.google.com/agent-app-with-alloydb-htap)

## Series
1. [Turn Dark Data into Structured Gold](https://github.com/jaswanthk993/dark-data-to-structured-gold)
2. [Zero ETL Data Federation from BigQuery to AlloyDB](https://github.com/jaswanthk993/bq-alloydb-zero-etl-federation)
3. [Power Your Agentic System with HTAP in AlloyDB](https://github.com/jaswanthk993/froyo-agentic-htap-app)
4. [Agent Evaluation with Gemini Agent Eval API](https://github.com/jaswanthk993/agent-eval-pipeline)
5. [Chat With Your Data using BigQuery Agents & Antigravity IDE](https://github.com/jaswanthk993/bigquery-conversational-analytics-agent)

## Tech Stack
- ADK-style Agent
- MCP Toolbox pattern
- Flask
- HTAP
- Python

## Architecture

```mermaid
graph TD
  A[User Message] --> B[Agent]
  B -->|check_allergens| C[Tool Layer]
  B -->|place_order| C
  C --> D[(HTAP DB: transactional + federated analytical)]
  D --> B
  B --> E[Conversational Reply]
```

## What it does
Defines two parameterised tools -- `check_allergens` and `place_order` -- exactly as the codelab's `tools.yaml` does for MCP Toolbox, then a tiny agent loop that pattern-matches a user message to a tool, extracts parameters, and executes it against the local HTAP-style database from Session 02. Exposed over a Flask chat endpoint.

## Running locally

```bash
git clone https://github.com/jaswanthk993/froyo-agentic-htap-app.git
cd froyo-agentic-htap-app
pip install -r requirements.txt
python seed.py
python app.py
```

## Production deployment note
Production version deploys the tools as a tools.yaml config on the MCP Toolbox container (Cloud Run), and the agent runs on Agent Development Kit (ADK) calling that Toolbox endpoint over HTTP.

## License
MIT — see [LICENSE](LICENSE).
