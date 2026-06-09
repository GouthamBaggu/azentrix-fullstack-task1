# Automated ETL Pipeline

## Project Overview

This project implements an automated ETL (Extract, Transform, Load) pipeline using Python. The pipeline extracts population data from a public CSV dataset, performs data cleaning and transformation, loads the processed data into an SQLite database, and logs each pipeline execution. The pipeline can also be scheduled to run automatically every 24 hours using APScheduler.

## Objectives

* Extract data from a public data source.
* Clean and transform the data.
* Create derived columns from existing data.
* Load processed data into a database.
* Maintain execution logs.
* Automate pipeline execution on a schedule.

---

## Technologies Used

* Python
* Pandas
* SQLite
* APScheduler
* Logging Module

---

## Project Structure

```text
azentrix-fullstack-task1/
│
├── data/
│   └── cleaned_data.csv
│
├── database/
│   └── etl_data.db
│
├── logs/
│   └── pipeline.log
│
├── screenshots/
│
├── main.py
├── etl_pipeline.py
├── requirements.txt
└── README.md
```

---

## ETL Workflow

### Extract

The pipeline extracts population data from a public CSV dataset:

https://raw.githubusercontent.com/datasets/population/master/data/population.csv

### Transform

The following transformations are applied:

* Handle missing values using `fillna(0)`
* Normalize column names to lowercase
* Create a new column: `population_millions`
* Create a new column: `population_category`

### Load

The transformed data is loaded into an SQLite database:

* Database: `etl_data.db`
* Table: `users_data`

---

## Derived Columns

### population_millions

Converts population values into millions.

Example:

| value      | population_millions |
| ---------- | ------------------- |
| 1400000000 | 1400                |

### population_category

Categorizes population values:

* High (> 100,000,000)
* Medium (> 10,000,000)
* Low (<= 10,000,000)

---

## Logging

Each pipeline run is logged in:

```text
logs/pipeline.log
```

The log captures:

* Timestamp
* Execution Status
* Number of Rows Loaded
* Error Messages (if any)

Example:

```text
2026-06-09 10:00:00 - INFO - SUCCESS | Rows Loaded: 5000
```

---

## Scheduling

The pipeline is automated using APScheduler.

Production Schedule:

```python
hours=24
```

For testing:

```python
seconds=10
```

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Navigate to the project directory:

```bash
cd azentrix-fullstack-task1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Project

Run the ETL pipeline manually:

```bash
python etl_pipeline.py
```

Run the scheduler:

```bash
python main.py
```

---

## Output Files

After execution, the following files are generated:

```text
data/cleaned_data.csv
database/etl_data.db
logs/pipeline.log
```

---

## Screenshots

Add screenshots of:

* Project Structure
* Pipeline Execution
* SQLite Database
* Log File
* Cleaned Dataset

inside the `screenshots` folder.

---

## Author

Goutham Sai

Data Science Student | Aspiring Data Engineer
