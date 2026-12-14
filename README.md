# API-to-DuckDB Automated Ingestion

[![CI](https://github.com/Anass-AZIZI/api-duckdb-pipeline/actions/workflows/ci.yml/badge.svg)](https://github.com/Anass-AZIZI/api-duckdb-pipeline/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![DuckDB](https://img.shields.io/badge/DuckDB-1.1-FFF000?logo=duckdb&logoColor=black)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker&logoColor=white)

A lightweight Python data pipeline that ingests JSON data, normalizes records into **Parquet**, and runs analytical SQL queries using **DuckDB** — packaged with **Docker** and **GitHub Actions CI**.

---

## Architecture

```
JSON / REST API ──▶ Python Normalizer ──▶ Parquet (data/processed/)
                                                  │
                                                  ▼
                                         DuckDB Analytical SQL
```

## Quick Start

```bash
git clone https://github.com/Anass-AZIZI/api-duckdb-pipeline.git
cd api-duckdb-pipeline

docker build -t api-duckdb-pipeline .
docker run --rm api-duckdb-pipeline
```

### Run Tests Locally
```bash
pip install -r requirements.txt
pytest tests/ -v
```
