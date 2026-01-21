# IncidentPulse

IncidentPulse is a Python-based command-line tool that ingests raw application logs and converts them into structured, validated events to support debugging, monitoring, and incident analysis.

The project focuses on clean data modelling, reproducible tooling, and real-world operational workflows rather than toy examples.

---

## Why this project

In application support, DevOps, and software engineering roles, a large part of the job involves:
- working with unstructured log data  
- identifying errors, latency issues, and patterns  
- turning noisy information into actionable insights  

IncidentPulse is designed to simulate that workflow end-to-end using production-style logs and a clean Python architecture.

---

## Current Features

### Log ingestion
- Reads `.log` files from a specified directory
- Parses timestamps, log levels, services, messages, and latency values
- Normalises log lines into structured Python objects

### Data validation
- Uses **Pydantic** models to enforce schema correctness
- Ensures timestamps, fields, and optional values are validated at ingest time

### Command-line interface
- Installable Python package with a real CLI entrypoint
- Simple and explicit commands

Example:
```bash
incidentpulse ingest sample_logs

Ingested 5 log events from sample_logs
2026-01-20T10:15:31+00:00 INFO auth user_login user_id=42 latency_ms=120
```

---
Project 
incidentpulse/
├── src/
│   └── incidentpulse/
│       ├── __init__.py
│       ├── cli.py          # CLI entrypoint
│       ├── ingest.py       # Log ingestion and parsing
│       └── models.py       # Pydantic data models
├── sample_logs/            # Realistic example logs
├── tests/                  # Test suite (to be expanded)
├── pyproject.toml
└── README.md

## Tech Stack

- **Python 3.11**
- **Pydantic** – data modelling and validation
- **Rich** – readable CLI output
- **Pandas** – planned for aggregation and metrics
- **Pytest** – testing (in progress)
- **Ruff** – linting and formatting

---

## Roadmap / Next Steps

Planned improvements to expand IncidentPulse into a full operational analysis tool:

### Metrics & Analysis
- Aggregate events by service and log level
- Compute error rates and latency statistics (average, p95)
- Identify spikes and abnormal behaviour

### Reporting
- Generate human-readable summaries (Markdown / HTML)
- Export structured results for further analysis

### Testing & Quality
- Unit tests for parsers and data models
- Validation of edge cases and malformed logs
- CI workflow to run tests and linting automatically

### Optional Extensions
- Anomaly detection using a simple statistical baseline
- Streamlit dashboard for visual inspection
- API interface using FastAPI
- Dockerised setup for reproducible runs

---

## Status

This project is actively developed and intentionally structured to reflect real-world Python engineering practices used in application support, DevOps, and junior software engineering roles.

<img width="226" height="28" alt="Screenshot 2026-01-21 162958" src="https://github.com/user-attachments/assets/287aa69c-e2ee-4632-842d-0c3ede62fcd0" />



