# AI Agent: Google Cloud Release Notes (Last 7 Days)

## Overview
This project implements an AI Agent using FastAPI and Google Cloud MCP Toolbox.  
The agent processes user queries and retrieves the latest Google Cloud release notes from BigQuery.

---

## Architecture

Client → FastAPI Agent (Cloud Run) → MCP Toolbox (Cloud Run) → BigQuery

---

## Features
- REST API using FastAPI
- MCP Toolbox integration for tool execution
- BigQuery public dataset usage
- Real-time release notes retrieval (last 7 days)
- Deployed on Google Cloud Run

---

## Tech Stack
- Python
- FastAPI
- Google Cloud Run
- MCP Toolbox
- BigQuery
- Docker

---

## SQL Query Used

```sql
SELECT 
  product_name,
  description,
  published_at
FROM 
  `bigquery-public-data.google_cloud_release_notes.release_notes`
WHERE 
  DATE(published_at) >= DATE_SUB(CURRENT_DATE(), INTERVAL 7 DAY)
ORDER BY 
  published_at DESC
LIMIT 10




Deployment
MCP Toolbox

Deployed on Google Cloud Run
URL: https://mcp-toolbox-1046431422586.asia-south1.run.app

Agent

Deployed on Google Cloud Run
URL: https://agent-app-1046431422586.asia-south1.run.app

How It Works