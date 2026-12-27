# AccuKnox AI Security Engineer – Assignment 1

**Candidate:** Raj Patil  
**Role:** AI Security Engineer  
**GitHub:** [Raj140503](https://github.com/Raj140503)

## Overview

This repository contains my solutions for Assignment 1 of the AccuKnox AI Security Engineer recruitment process.

The assignment focuses on Python programming, REST API integration, data processing, data validation, database management, and data visualization.

I implemented three independent Python applications to demonstrate practical understanding of API consumption, structured data processing, and SQLite database operations.

## Project Structure

```text
AccuKnox-Assignment/
│
├── BookVault/
│   ├── app.py
│   ├── requirements.txt
│   ├── README.md
│   └── .gitignore
│
├── StudentScoreAnalytics/
│   ├── app.py
│   ├── requirements.txt
│   ├── student_score_analysis.png
│   ├── README.md
│   └── .gitignore
│
├── CSVToSQLite/
│   ├── app.py
│   ├── users.csv
│   ├── requirements.txt
│   ├── README.md
│   └── .gitignore
│
├── README.md
└── Assignment 1.pdf
```

## Task 1 – REST API Integration and SQLite

### BookVault

**Description:**

Developed a Python application that retrieves book information from the Open Library Search API, processes the API response, stores book records in SQLite, and displays the stored data.

**Key Features:**
- REST API integration using Python Requests.
- Data extraction and normalization.
- SQLite database creation and management.
- Duplicate prevention using unique constraints.
- Database verification and logging.

**Technologies:** Python, Requests, REST API, SQLite, SQL.

**Project Documentation:** [BookVault README](./BookVault/README.md)

**Source Code:** [View BookVault](./BookVault/)

## Task 2 – Student Score Analysis and Visualization

### StudentScoreAnalytics

**Description:**

Developed a data analytics application that retrieves student examination records from a public REST API, validates and processes subject scores, calculates student and class averages, and generates a performance visualization.

**Key Features:**
- Retrieved 2,000 student records from an external API.
- Data cleaning and validation using Pandas.
- Individual student average calculations.
- Overall class performance analysis.
- Bar chart displaying the top 20 students with a class-average reference line.

**Technologies:** Python, Requests, Pandas, Matplotlib.

**Project Documentation:** [StudentScoreAnalytics README](./StudentScoreAnalytics/README.md)

**Source Code:** [View StudentScoreAnalytics](./StudentScoreAnalytics/)

**Generated Visualization:**

![Student Score Analysis](./StudentScoreAnalytics/student_score_analysis.png)

## Task 3 – CSV Data Ingestion into SQLite

### CSVToSQLite

**Description:**

Developed a Python application that reads user information from a CSV file, validates names and email addresses, identifies invalid and duplicate records, and inserts valid records into an SQLite database.

**Key Features:**
- CSV file processing and validation.
- Email format validation using regular expressions.
- Email normalization and duplicate detection.
- Bulk insertion using SQLite and `executemany()`.
- Parameterized SQL queries.
- Database-level duplicate prevention.
- Logging and exception handling.

**Technologies:** Python, CSV, SQLite, SQL, Regular Expressions, Logging.

**Project Documentation:** [CSVToSQLite README](./CSVToSQLite/README.md)

**Source Code:** [View CSVToSQLite](./CSVToSQLite/)

## Skills Demonstrated

| Category | Skills and Technologies |
|---|---|
| Programming | Python |
| API Integration | REST APIs, HTTP Requests, JSON |
| Data Processing | Pandas, Data Cleaning, Data Validation |
| Data Visualization | Matplotlib, Bar Charts |
| Database | SQLite, SQL, Database Design |
| Data Ingestion | CSV Processing, Bulk Insertion |
| Data Integrity | Constraints, Duplicate Handling |
| Development Practices | Logging, Exception Handling, Modular Programming |

## How to Run the Projects

Clone the repository:

```bash
git clone https://github.com/Raj140503/AccuKnox-Assignment.git
```

Navigate to the required project directory:

```bash
cd AccuKnox-Assignment/BookVault
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install the project's dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Repeat the process from the corresponding directory for the other projects.

## Conclusion

Through these three projects, I demonstrated practical Python development skills, API integration, data processing, validation, database management, and visualization.

Each application focuses on a different aspect of software and data engineering while following structured implementation practices.

---

**Submitted by:** Raj Patil  
**Assignment:**
