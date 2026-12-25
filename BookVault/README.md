# BookVault – REST API Based Book Management System

A Python application that retrieves book information from the Open Library REST API, stores records in a local SQLite database, and displays the stored collection in a formatted table.

## 1. Project Overview

BookVault demonstrates how to integrate an external REST API with a relational database using Python.

The application performs the following operations:

- Fetches book records from the Open Library Search API.
- Parses JSON responses and extracts relevant book information.
- Handles missing authors and publication years.
- Stores book records in a local SQLite database.
- Prevents duplicate entries using unique book identifiers.
- Retrieves stored records using SQL queries.
- Displays the book collection in a formatted terminal output.
- Performs database integrity verification.

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| Requests | REST API communication |
| Open Library API | External book data source |
| SQLite | Local relational database |
| SQL | Database operations |
| Logging | Application monitoring |

## 3. Application Architecture

```text
             Open Library REST API
                       |
                       v
                API Request
                       |
                       v
                 JSON Response
                       |
                       v
                Data Extraction
                       |
                       v
                Data Normalization
                       |
                       v
                SQLite Database
                       |
                       v
                 SQL Retrieval
                       |
                       v
               Formatted Output
```

## 4. Database Schema

The application creates a SQLite database named `books.db` containing a `books` table.

| Column | Data Type | Constraints |
|---|---|---|
| id | INTEGER | Primary Key, Auto Increment |
| work_key | TEXT | NOT NULL, UNIQUE |
| title | TEXT | NOT NULL |
| author | TEXT | NOT NULL, DEFAULT 'Unknown' |
| publication_year | INTEGER | Nullable |

### Data Handling

- Missing author information is stored as `Unknown`.
- Missing publication years are stored as SQL `NULL`.
- Unique `work_key` values prevent duplicate book records.
- Parameterized SQL queries are used for database insertion.

## 5. Project Structure

```text
BookVault/
│
├── app.py
│
├── books.db
│
├── requirements.txt
│
├── README.md
│
├── .gitignore
│
└── .venv/
```

**Note:** `books.db` is generated automatically when the application runs. `.venv/` contains the local Python virtual environment.

## 6. Installation and Setup

### Prerequisites

- Python 3.10 or higher
- Internet connection
- Visual Studio Code or another Python editor

### Step 1: Clone the repository

```bash
git clone https://github.com/Raj140503/AccuKnox-Assignment/tree/main/BookVault
cd BookVault
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

### Step 3: Activate the virtual environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Run the application

```bash
python app.py
```

The application initializes the database, retrieves book records, saves new entries, and displays the stored collection.

## 7. API Information

**API Provider:** Open Library

**API Documentation:** https://openlibrary.org/developers/api

**Endpoint:**

```text
https://openlibrary.org/search.json
```

**Example request:**

```text
https://openlibrary.org/search.json?q=python&limit=20
```

The application extracts these fields:

- `key` – Unique Open Library work identifier.
- `title` – Book title.
- `author_name` – Author information.
- `first_publish_year` – First publication year.

## 8. Error Handling and Data Integrity

The application includes:

- HTTP status validation.
- Request timeout handling.
- Network exception handling.
- API response validation.
- Required-field validation.
- Duplicate record prevention.
- SQLite transaction handling.
- Database integrity checks using `PRAGMA integrity_check`.

## 9. Expected Output

```text
========== BOOKVAULT SUMMARY ==========
Books fetched from API: 20
New books inserted: 20
Total books in database: 20
=======================================

BOOKVAULT - STORED BOOK COLLECTION

ID    TITLE                    AUTHOR              YEAR
---------------------------------------------------------
1     Learning Python          Mark Lutz           1999
2     Python Cookbook          Alex Martelli       2002
3     Fluent Python            Luciano Ramalho     2015

Total records displayed: 20
```

*The actual output depends on the records returned by the API and the existing database contents.*

When the application is executed again, previously stored records are ignored rather than inserted again.

## 10. Future Improvements

Potential enhancements include:

- Search books by title or author.
- Add book update and deletion operations.
- Introduce pagination for larger API responses.
- Add automated unit and integration tests.
- Build a web-based interface.
- Add configurable search parameters.

## 11. Learning Outcomes

This project demonstrates practical experience with:

- REST API integration.
- JSON parsing and data normalization.
- Python exception handling and logging.
- Relational database design.
- SQL queries and parameterized insertion.
- Database constraints and data integrity.
- Building a modular Python application.

---

**Developed as part of a Python programming and database integration assignment.**
