# Football Data Pipeline

A personal data engineering project exploring how live football match data can be collected, processed, stored and eventually visualised.

The project uses a football data API to retrieve fixture information, Python to handle data ingestion, Apache Spark Structured Streaming to explore data processing, and PostgreSQL as the intended storage layer.

**Project status:** Work in progress.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Data ingestion |
| Requests | Retrieving data from the football API |
| JSON | Temporary data storage |
| Apache Spark | Structured Streaming and data processing |
| PostgreSQL | Intended database storage |
| PySpark | Interacting with Spark through Python |

## Project Overview

The project is divided into two main stages:

### 1. Data Ingestion

The `data_ingestion.py` script:

- Connects to a football data API.
- Retrieves live fixture information.
- Extracts match information, including teams and scores.
- Saves API responses as timestamped JSON files.

### 2. Data Processing

The `data_processing.py` script explores the use of Apache Spark Structured Streaming to:

- Monitor a directory containing JSON files.
- Define a schema for incoming football data.
- Extract relevant match information.
- Prepare processed data for storage in PostgreSQL using JDBC.

## Project Structure

```text
FootballAnalytics/
│
├── data_ingestion.py
├── data_processing.py
├── data/
│   └── (generated JSON files)
├── requirements.txt
└── README.md
```

## Current Development Status

- [x] Connect to football data API.
- [x] Retrieve live fixture information.
- [x] Save API responses as JSON files.
- [x] Create an initial Spark Structured Streaming implementation.
- [x] Define an initial PostgreSQL JDBC connection.
- [ ] Align the API response structure with the Spark schema.
- [ ] Verify successful Spark processing.
- [ ] Verify data is written successfully to PostgreSQL.
- [ ] Develop analytical queries.
- [ ] Build an interactive football dashboard.

## Future Improvements

- Improve API error handling and data validation.
- Implement secure configuration using environment variables.
- Develop a reliable, recurring data ingestion process.
- Complete the Spark-to-PostgreSQL pipeline.
- Analyse team and player performance.
- Build an interactive dashboard to visualise football data.

## Learning Objectives

This project is helping me develop practical experience with API integration, data ingestion, JSON data handling, Apache Spark, SQL databases and the design of data engineering pipelines.
