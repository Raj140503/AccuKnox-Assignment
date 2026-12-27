# CSVToSQLite – CSV Data Ingestion and Database Management

A Python-based data ingestion application that reads user records from a CSV file, validates input data, and stores valid records in an SQLite relational database.

## Project Overview

CSVToSQLite demonstrates a structured data ingestion workflow using Python, CSV processing, data validation, and SQLite.

The application reads user information from a CSV file, validates names and email addresses, identifies invalid or duplicate records, and inserts valid records into an SQLite database.

It also uses parameterized SQL queries and database constraints to maintain data integrity and prevent duplicate entries.

## Features

- **CSV File Processing:** Reads user records from structured CSV files.
- **Input Validation:** Validates names and email address formats.
- **Data Cleaning:** Normalizes email addresses to lowercase.
- **Duplicate Detection:** Identifies duplicate email addresses in the input data.
- **SQLite Integration:** Creates and manages a relational database.
- **Bulk Insertion:** Uses `executemany()` for efficient record insertion.
- **SQL Injection Prevention:** Uses parameterized SQL queries.
- **Duplicate Prevention:** Enforces unique email constraints and conflict handling.
- **Error Handling:** Handles missing files, invalid CSV structures, and database errors.
- **Logging:** Tracks ingestion results and application execution.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3 | Application development |
| CSV Module | Reading CSV records |
| SQLite | Relational database storage |
| SQL | Database operations |
| Regular Expressions | Email validation |
| Logging | Execution monitoring |

## Project Structure

```text
CSVToSQLite/
│
├── app.py           # Main application
├── users.csv        # Input CSV dataset
├── users.db         # Generated SQLite database
├── requirements.txt # Dependencies
├── README.md        # Project documentation
└── .gitignore       # Git ignored files
```

## Input Dataset

The application reads user information from `users.csv`.

**Expected CSV format:**

```csv
name,email
Raj Patil,raj@example.com
Amit Sharma,amit@example.com
Priya Shah,priya@example.com
```

The CSV file must contain the required columns:

- `name`
- `email`

## Database Design

**Database:** `users.db`

**Table:** `users`

| Column | Data Type | Description |
|---|---|---|
| id | INTEGER | Primary key |
| name | TEXT | User's name; NOT NULL |
| email | TEXT | User's email; NOT NULL and UNIQUE |
| created_at | TIMESTAMP | Record creation timestamp |

The database uses a UNIQUE constraint on the email column to prevent duplicate user records.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Raj140503/AccuKnox-Assignment.git
```

### 2. Navigate to the project directory

```bash
cd AccuKnox-Assignment/CSVToSQLite
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

This project uses Python standard-library modules, so no external packages are required.

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

## Data Ingestion Workflow

The application follows these steps:

1. Reads user records from the CSV file.
2. Checks whether the input file exists and contains the required columns.
3. Validates names and email addresses.
4. Normalizes email addresses to lowercase.
5. Identifies invalid and duplicate input records.
6. Initializes the SQLite database and creates the users table.
7. Inserts valid records using parameterized SQL queries.
8. Prevents duplicate database entries using unique constraints.
9. Retrieves and displays the stored user records.

## Example Execution

**First execution:**

```text
Starting CSV-to-SQLite ingestion...

Valid users found: 5
Rejected records: 0
New records inserted: 5
Total records in database: 5
```

**Second execution:**

```text
Starting CSV-to-SQLite ingestion...

Valid users found: 5
Rejected records: 0
New records inserted: 0
Total records in database: 5
```

*The output above illustrates the expected behavior; exact log wording and counts depend on the input CSV and database state.*

## Error Handling and Data Integrity

The application incorporates several validation and database safeguards:

- Rejects empty or invalid names.
- Rejects malformed email addresses.
- Detects duplicate email addresses in the CSV input.
- Handles missing CSV files and invalid headers.
- Uses parameterized SQL queries to safely insert data.
- Uses database-level UNIQUE constraints to prevent duplicate emails.
- Handles database exceptions and logs execution details.

## Key Concepts Demonstrated

- Python file handling
- CSV data ingestion
- Data validation and normalization
- Regular expressions
- SQLite database management
- SQL constraints
- Parameterized queries
- Bulk database insertion
- Duplicate handling
- Exception handling and logging

## Author

**Raj Patil**

GitHub: https://github.com/Raj140503

---

**Project:** CSVToSQLite  
**Purpose:** Reliable CSV data ingestion, validation, and SQLite database management.
