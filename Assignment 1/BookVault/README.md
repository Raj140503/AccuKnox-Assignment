# BookVault – REST API to SQLite Data Pipeline

A Python-based application that retrieves book information from the Open Library REST API, stores structured records in an SQLite database, and displays the stored data.

## Project Overview

BookVault demonstrates a simple and reliable data ingestion pipeline using Python, REST APIs, and SQLite.

The application fetches book records from Open Library, processes the API response, stores the relevant information in a local relational database, and retrieves records for display.

## Features

- **REST API Integration:** Fetches book information using the Open Library Search API.
- **Data Processing:** Extracts and normalizes relevant book attributes.
- **SQLite Database:** Stores book records in a structured relational table.
- **Duplicate Prevention:** Uses unique constraints to prevent duplicate book records.
- **Data Retrieval:** Reads stored records from SQLite and displays them.
- **Logging:** Tracks application execution and database operations.
- **Database Verification:** Checks the database contents after ingestion.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3 | Application development |
| Requests | REST API communication |
| SQLite | Relational database storage |
| SQL | Database operations |
| Logging | Execution tracking |

## Project Structure

```text
BookVault/
│
├── app.py              # Main application
├── requirements.txt    # Python dependencies
├── README.md           # Project documentation
├── .gitignore          # Git ignored files
└── books.db            # SQLite database (generated locally)
```

## API Information

**API Provider:** Open Library

**Endpoint:**
```text
https://openlibrary.org/search.json?q=python
```

The application retrieves book information from the API and processes fields such as:

- Book title
- Author name
- First publication year
- Open Library work identifier

API Documentation: https://openlibrary.org/dev/docs/api/search

## Database Design

**Database:** `books.db`

**Table:** `books`

| Column | Data Type | Description |
|---|---|---|
| id | INTEGER | Primary key |
| work_key | TEXT | Unique Open Library identifier |
| title | TEXT | Book title |
| author | TEXT | Author name |
| publication_year | INTEGER | First publication year |

The `work_key` column has a UNIQUE constraint to prevent duplicate book entries.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Raj140503/AccuKnox-Assignment.git
```

### 2. Navigate to the project directory

```bash
cd AccuKnox-Assignment/BookVault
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

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

## Expected Execution

On the first successful execution:

- Retrieves book records from the Open Library API.
- Initializes the SQLite database.
- Inserts new book records.
- Displays the stored records.

On subsequent executions:

- Fetches the API data again.
- Prevents duplicate records through the unique constraint.
- Retrieves and displays the existing records.

**Example execution summary:**

```text
Retrieved books: 20
New records inserted: 20

Database initialized successfully.
Book records retrieved successfully.
```

On a subsequent run:

```text
Retrieved books: 20
New records inserted: 0

Existing records retrieved from SQLite.
```

*The exact output may vary depending on API results and the existing database contents.*

## Key Concepts Demonstrated

- REST API integration
- Python data processing
- SQLite database management
- SQL constraints and data integrity
- Duplicate handling
- Exception handling
- Logging and application debugging
- Database verification

## Author

**Raj Patil**

GitHub: https://github.com/Raj140503

---

**Project:** BookVault  
**Purpose:** Python REST API integration and SQLite database management.
