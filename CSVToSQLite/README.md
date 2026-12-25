# CSV to SQLite Data Ingestion

A Python-based data ingestion application that reads user information from CSV files, validates records, and stores clean data in a structured SQLite database.

## Features

- CSV file processing using Python's built-in CSV module.
- Input validation for names and email addresses.
- Email normalization and duplicate detection.
- SQLite database and table creation.
- Secure parameterized SQL queries.
- Transaction-based database operations.
- Duplicate prevention using database constraints.
- Database record retrieval and verification.
- Logging and error handling.

## Technology Stack

- Python 3.12
- SQLite
- SQL
- CSV
- Regular Expressions
- Python Logging

## Project Structure

```text
CSVToSQLite/
│
├── app.py
├── users.csv
├── users.db
├── requirements.txt
├── .gitignore
└── README.md
```

Note: `users.db` is generated automatically when the application runs and is excluded from Git.

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/Raj140503/AccuKnox-Assignment.git
```

### 2. Navigate to the project

```bash
cd AccuKnox-Assignment/CSVToSQLite
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Run the application

```bash
python app.py
```

No third-party packages are required. The application uses Python's standard library.

## Input Format

The input CSV file must contain the following columns:

| Column | Description |
|---|---|
| name | User's full name |
| email | Valid email address |

## Database Design

The SQLite database contains a `users` table with:

- `id`: Auto-incrementing primary key.
- `name`: Required user name.
- `email`: Required unique email address.
- `created_at`: Automatic record creation timestamp.

## Validation and Testing

The application was tested for:

- Valid CSV records.
- Missing names.
- Invalid email addresses.
- Short names.
- Duplicate email addresses.
- Repeated application execution.

Test results confirmed that invalid records are rejected and duplicate database entries are prevented.

## Purpose

This project demonstrates practical data ingestion, data validation, SQL database operations, transaction handling, and reliable Python application development.
