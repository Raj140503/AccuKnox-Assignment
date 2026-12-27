# 1. IMPORTS
import sqlite3
import logging
from typing import Any
import requests


# 2. CONFIGURATION
API_URL = "https://openlibrary.org/search.json"
DEFAULT_QUERY = "python"
DEFAULT_LIMIT = 20
REQUEST_TIMEOUT = 15
DATABASE_NAME = "books.db"


# 3. LOGGING CONFIGURATION
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


# 4. STEP 6.3 — API FUNCTION

def fetch_books(
    query: str = DEFAULT_QUERY,
    limit: int = DEFAULT_LIMIT
) -> list[dict[str, Any]]:    

    """
    Fetch book records from the Open Library REST API.

    Args:
        query: Search term for finding books.
        limit: Maximum number of records to retrieve.

    Returns:
        A list of book records in dictionary format.
    """

    if not query.strip():
        raise ValueError("Search query cannot be empty.")

    if limit <= 0:
        raise ValueError("Limit must be greater than zero.")

    params = {
        "q": query,
        "limit": limit,
        "fields": "key,title,author_name,first_publish_year"
    }

    logger.info("Fetching books for query: %s", query)

    try:
        response = requests.get(
            API_URL,
            params=params,
            timeout=REQUEST_TIMEOUT
        )

        # Check whether the HTTP request succeeded
        response.raise_for_status()

        # Convert JSON response into Python objects
        data = response.json()

        if not isinstance(data, dict):
            raise ValueError("Unexpected API response format.")

        books = data.get("docs", [])

        if not isinstance(books, list):
            raise ValueError("Invalid book records returned by API.")

        # Keep only valid dictionary records
        valid_books = [
            book for book in books
            if isinstance(book, dict) and book.get("key")
        ]

        logger.info("Successfully retrieved %d books.", len(valid_books))

        return valid_books

    except requests.exceptions.Timeout as exc:
        logger.error("API request timed out.")
        raise RuntimeError("The API server took too long to respond.") from exc

    except requests.exceptions.HTTPError as exc:
        logger.error("HTTP error occurred: %s", exc)
        raise RuntimeError("The API returned an unsuccessful HTTP status.") from exc

    except requests.exceptions.RequestException as exc:
        logger.error("Network error occurred: %s", exc)
        raise RuntimeError("Unable to connect to the book API.") from exc

    except ValueError:
        logger.exception("Invalid API response.")
        raise

def get_database_connection() -> sqlite3.Connection:
    """
    Establish a connection to the SQLite database.
    """

    connection = sqlite3.connect(DATABASE_NAME)

    # Return rows as dictionary-like objects
    connection.row_factory = sqlite3.Row

    return connection


def initialize_database() -> None:
    """
    Create the books table if it does not already exist.
    """

    create_table_query = """
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            work_key TEXT NOT NULL UNIQUE,
            title TEXT NOT NULL,
            author TEXT NOT NULL DEFAULT 'Unknown',
            publication_year INTEGER
        );
    """

    with get_database_connection() as connection:
        connection.execute(create_table_query)

    logger.info("Database initialized successfully.")


def normalize_book(book: dict[str, Any]) -> dict[str, Any]:
    """
    Convert an API book record into a database-ready format.
    """

    work_key = book.get("key")
    title = book.get("title")

    authors = book.get("author_name") or []
    author = authors[0] if authors else "Unknown"

    publication_year = book.get("first_publish_year")

    # Validate required fields
    if not work_key or not title:
        raise ValueError("Book must contain a work key and title.")

    # Validate publication year
    if not isinstance(publication_year, int):
        publication_year = None

    return {
        "work_key": work_key.strip(),
        "title": title.strip(),
        "author": author.strip() if isinstance(author, str) and author.strip() else "Unknown",
        "publication_year": publication_year
    }


def save_books(books: list[dict[str, Any]]) -> int:
    """
    Save normalized book records into SQLite.

    Returns:
        Number of newly inserted records.
    """

    insert_query = """
        INSERT OR IGNORE INTO books (
            work_key,
            title,
            author,
            publication_year
        )
        VALUES (?, ?, ?, ?);
    """

    inserted_count = 0

    with get_database_connection() as connection:

        for book in books:
            try:
                normalized = normalize_book(book)

                cursor = connection.execute(
                    insert_query,
                    (
                        normalized["work_key"],
                        normalized["title"],
                        normalized["author"],
                        normalized["publication_year"]
                    )
                )

                inserted_count += cursor.rowcount

            except ValueError as error:
                logger.warning("Skipping invalid book record: %s", error)

    logger.info("Inserted %d new books.", inserted_count)

    return inserted_count


def get_all_books() -> list[sqlite3.Row]:
    """
    Retrieve all stored books from the database.
    """

    select_query = """
        SELECT
            id,
            title,
            author,
            publication_year
        FROM books
        ORDER BY title ASC;
    """

    with get_database_connection() as connection:
        books = connection.execute(select_query).fetchall()

    logger.info("Retrieved %d books from SQLite.", len(books))

    return books


def verify_database() -> None:
    """
    Verify database integrity and record count.
    """

    with get_database_connection() as connection:

        integrity = connection.execute(
            "PRAGMA integrity_check;"
        ).fetchone()[0]

        total_books = connection.execute(
            "SELECT COUNT(*) FROM books;"
        ).fetchone()[0]

        duplicate_keys = connection.execute("""
            SELECT COUNT(*)
            FROM (
                SELECT work_key
                FROM books
                GROUP BY work_key
                HAVING COUNT(*) > 1
            );
        """).fetchone()[0]

    if integrity != "ok":
        raise RuntimeError("Database integrity verification failed.")

    if duplicate_keys:
        raise RuntimeError("Duplicate book identifiers detected.")

    logger.info(
        "Database verification passed. Total records: %d",
        total_books
    )



def display_books(books: list[sqlite3.Row]) -> None:
    """
    Display database records in a formatted table.
    """

    if not books:
        print("\nNo books found in the database.")
        return

    print("\n" + "=" * 105)
    print("BOOKVAULT - STORED BOOK COLLECTION".center(105))
    print("=" * 105)

    print(
        f"{'ID':<5}"
        f"{'TITLE':<45}"
        f"{'AUTHOR':<35}"
        f"{'YEAR':<10}"
    )

    print("-" * 105)

    for book in books:
        title = book["title"]
        author = book["author"]
        year = book["publication_year"] or "Unknown"

        print(
            f"{book['id']:<5}"
            f"{title[:43]:<45}"
            f"{author[:33]:<35}"
            f"{str(year):<10}"
        )

    print("=" * 105)
    print(f"Total records displayed: {len(books)}")




    # Paste the complete Step 6.3 function here


# 5. STEP 6.5 — TEST THE FUNCTION


if __name__ == "__main__":
    try:
        initialize_database()

        books = fetch_books()

        inserted = save_books(books)

        stored_books = get_all_books()

        print("\n========== BOOKVAULT SUMMARY ==========")
        print(f"Books fetched from API: {len(books)}")
        print(f"New books inserted: {inserted}")
        print(f"Total books in database: {len(stored_books)}")
        print("=======================================")

        display_books(stored_books)

    except (RuntimeError, ValueError, sqlite3.Error) as error:
        logger.error("Application failed: %s", error)


    # Paste the complete Step 6.5 testing code here