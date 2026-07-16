# Marketing Campaign Analyzer

The Marketing Campaign Analyzer is a data engineering and visualization project that processes marketing campaign data and provides insights through an interactive dashboard.

## Overview

The project consists of three main components:
1. **PostgreSQL Database**: Stores the raw and transformed marketing data.
2. **ETL Pipeline**: Extracts data from a CSV dataset, transforms it (cleaning and feature engineering), and loads it into the database.
3. **Streamlit Dashboard**: Connects to the database to present an interactive web interface for analyzing the campaign data.

## Project Structure

- `data/`: Contains the raw dataset (`marketing_campaign_dataset.csv`).
- `database/`: Database initialization scripts (`schema.sql`).
- `etl/`: Python scripts for the Extract, Transform, Load pipeline.
- `sql/`: SQL scripts for data analysis.
- `dashboard/`: Streamlit application code.
- `tests/`: Unit tests for the ETL pipeline.
- `config/`: Configuration and logging setup.

## Running Locally with Docker Compose

The easiest way to run the project is using Docker Compose, which will spin up the database, run the ETL pipeline, and start the dashboard.

### Prerequisites

- Docker and Docker Compose installed
- A `.env` file based on `.env.example`

### Steps

1. **Clone the repository** (if you haven't already).
2. **Create the `.env` file:**
   Copy the `.env.example` file and rename it to `.env`. Configure the environment variables as needed.
3. **Ensure data is present:**
   Make sure `marketing_campaign_dataset.csv` is in the `data/` directory.
4. **Run Docker Compose:**
   ```bash
   docker-compose up --build
   ```
   This command will:
   - Start the PostgreSQL database.
   - Run the ETL container to process data and exit when finished.
   - Start the Streamlit dashboard after the ETL job completes.
5. **Access the Dashboard:**
   Open your browser and navigate to [http://localhost:8501](http://localhost:8501).

## Development

If you prefer to run the components separately for development:

1. Start the database:
   ```bash
   docker-compose up -d postgres
   ```
2. Set up a Python virtual environment and install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the ETL pipeline:
   ```bash
   python run_pipeline.py
   ```
4. Run the Streamlit dashboard:
   ```bash
   streamlit run dashboard/app.py
   ```
