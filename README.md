# Docker Data Pipeline

Production-ready containerized ETL pipeline with Docker and docker-compose.

## Overview

Containerized data processing solution that:
- Extracts transaction data
- Transforms with validation and enrichment
- Aggregates daily and category summaries
- Runs consistently across all environments

**Status:** Production Ready | **Container:** Docker | **Language:** Python

## Tech Stack

- **Docker** - Containerization
- **Docker Compose** - Orchestration
- **Pandas** - Data manipulation
- **Python 3.11** - Core language

## How to Run

### Option 1: Docker Compose (Easiest)
```bash
docker-compose up --build
```

### Option 2: Docker (Manual)
```bash
docker build -t data-pipeline .
docker run -v $(pwd)/output:/app/output data-pipeline
```

## Project Structure

## Key Features

✅ **Containerized:** Runs same everywhere
✅ **Reproducible:** Version-locked dependencies
✅ **Scalable:** Ready for Kubernetes
✅ **Volume Mounting:** Persistent output storage

## Skills Demonstrated

- ✅ Docker concepts and best practices
- ✅ Docker Compose for multi-container setup
- ✅ Container optimization
- ✅ Data persistence with volumes

---

**Created:** June 25, 2026  
**Status:** Production Ready ✅  
**Author:** Federico Coletti
