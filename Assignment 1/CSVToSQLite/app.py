import csv
import logging
import re
from pathlib import Path
import sqlite3

CSV_FILE = Path(__file__).parent / "users.csv"
DATABASE_FILE = Path(__file__).parent / "users.db"

REQUIRED_COLUMNS = {"name", "email"}

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


def validate_user(name: str, email: str) -> bool:
    """
    Validate user name and email address.
    """
    if not name or not email:
        return False

    if len(name) < 2:
        return False

    email_pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    return bool(re.fullmatch(email_pattern, email))


def read_users_from_csv(
    file_path: Path
) -> list[dict[str, str]]:
    """
    Read and validate user records from a CSV file.
    """
    if not file_path.exists():
        raise FileNotFoundError(
            f"CSV file not found: {file_path}"
        )

    valid_users = []
    rejected_count = 0
    seen_emails = set()

    with file_path.open(
        mode="r",
        encoding="utf-8-sig",
        newline=""
    ) as csv_file:

        reader = csv.DictReader(csv_file)

        if not reader.fieldnames:
            raise ValueError("CSV file is empty or missing headers.")

        reader.fieldnames = [
            column.strip().lower()
            for column in reader.fieldnames
        ]

        missing_columns = REQUIRED_COLUMNS - set(reader.fieldnames)

        if missing_columns:
            raise ValueError(
                f"Missing required columns: {sorted(missing_columns)}"
            )

        for row in reader:
            name = (row.get("name") or "").strip()
            email = (row.get("email") or "").strip().lower()

            if not validate_user(name, email):
                rejected_count += 1
                continue

            if email in seen_emails:
                rejected_count += 1
                continue

            seen_emails.add(email)

            valid_users.append({
                "name": name,
                "email": email
            })

    logger.info("Valid users found: %d", len(valid_users))
    logger.info("Rejected records: %d", rejected_count)

    return valid_users

def get_database_connection():
    """
    Establish a connection to the SQLite database.
    """
    connection = sqlite3.connect(DATABASE_FILE)
    connection.row_factory = sqlite3.Row

    return connection

def initialize_database() -> None:
    """
    Create the users table if it does not already exist.
    """
    create_table_query = """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """

    with get_database_connection() as connection:
        connection.execute(create_table_query)

    logger.info("SQLite database initialized successfully.")

def insert_users(
    users: list[dict[str, str]]
) -> int:
    """
    Insert validated user records into SQLite.
    Existing email addresses are skipped.
    """
    if not users:
        logger.warning("No valid users available for insertion.")
        return 0

    insert_query = """
        INSERT INTO users (name, email)
        VALUES (?, ?)
        ON CONFLICT(email) DO NOTHING;
    """

    inserted_count = 0

    with get_database_connection() as connection:
        cursor = connection.executemany(
            insert_query,
            [
                (user["name"], user["email"])
                for user in users
            ]
        )

        inserted_count = cursor.rowcount

    logger.info(
        "Successfully inserted %d new user records.",
        inserted_count
    )

    return inserted_count

def fetch_all_users() -> list[dict]:
    """
    Retrieve all users stored in the SQLite database.
    """
    select_query = """
        SELECT id, name, email, created_at
        FROM users
        ORDER BY id;
    """

    with get_database_connection() as connection:
        cursor = connection.execute(select_query)
        records = cursor.fetchall()

    return [dict(record) for record in records]

def display_users(users: list[dict]) -> None:
    """
    Display stored user records in a readable format.
    """
    print("\n========== STORED USER RECORDS ==========")

    if not users:
        print("No user records found.")
        return

    for user in users:
        print(
            f"ID: {user['id']} | "
            f"Name: {user['name']} | "
            f"Email: {user['email']} | "
            f"Created: {user['created_at']}"
        )

    print("=========================================")
    print(f"Total users in database: {len(users)}")

def main() -> None:
    """
    Execute the CSV-to-SQLite data ingestion workflow.
    """
    try:
        logger.info("Starting CSV-to-SQLite ingestion...")

        # Step 1: Read and validate CSV records
        users = read_users_from_csv(CSV_FILE)

        # Step 2: Initialize the SQLite database
        initialize_database()

        # Step 3: Insert validated records
        inserted_count = insert_users(users)

        # Step 4: Retrieve stored records
        stored_users = fetch_all_users()

        # Step 5: Display database contents
        display_users(stored_users)

        print(f"\nNew records inserted: {inserted_count}")
        logger.info("CSV-to-SQLite ingestion completed.")

    except (FileNotFoundError, ValueError, sqlite3.Error) as error:
        logger.exception("Application failed: %s", error)


if __name__ == "__main__":
    main()