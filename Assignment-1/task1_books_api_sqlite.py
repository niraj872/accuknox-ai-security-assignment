from contextlib import contextmanager
import sqlite3
from pathlib import Path
from typing import Any
import requests

API_URL = "https://openlibrary.org/search.json"
DB_PATH = Path(__file__).parent / "outputs" / "books.db"


@contextmanager
def database_connection(db_path):
    con = sqlite3.connect(db_path)
    try:
        with con:
            yield con
    finally:
        con.close()


def fetch_books(query: str = "python programming", limit: int = 10) -> list[dict[str, Any]]:
    if not query.strip():
        raise ValueError("Search query must not be empty")
    if not 1 <= limit <= 100:
        raise ValueError("limit must be between 1 and 100")
    response = requests.get(API_URL, params={"q": query, "limit": limit,
        "fields": "title,author_name,first_publish_year"}, timeout=20)
    response.raise_for_status()
    payload = response.json()
    if not isinstance(payload, dict) or not isinstance(payload.get("docs"), list):
        raise ValueError("Unexpected API response")
    books = []
    for item in payload["docs"]:
        if not isinstance(item, dict) or not item.get("title"):
            continue
        authors = item.get("author_name") or []
        year = item.get("first_publish_year")
        books.append({"title": str(item["title"]).strip(),
            "author": str(authors[0]).strip() if authors else None,
            "publication_year": year if isinstance(year, int) else None})
    return books

def initialize_database(db_path: Path = DB_PATH) -> None:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with database_connection(db_path) as con:
        con.execute("""CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL,
            author TEXT, publication_year INTEGER,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(title, author, publication_year))""")

def save_books(books: list[dict[str, Any]], db_path: Path = DB_PATH) -> int:
    initialize_database(db_path)
    with database_connection(db_path) as con:
        before = con.total_changes
        con.executemany("""INSERT OR IGNORE INTO books
            (title, author, publication_year)
            VALUES (:title, :author, :publication_year)""", books)
        return con.total_changes - before

def display_books(db_path: Path = DB_PATH) -> list[tuple]:
    with database_connection(db_path) as con:
        rows = con.execute("""SELECT id,title,author,publication_year
            FROM books ORDER BY title COLLATE NOCASE""").fetchall()
    print(f"{'ID':<4} {'TITLE':<42} {'AUTHOR':<25} YEAR")
    for row in rows:
        print(f"{row[0]:<4} {row[1][:40]:<42} {(row[2] or 'Unknown')[:23]:<25} {row[3] or 'N/A'}")
    if not rows:
        print("No books found.")
    return rows

def main():
    try:
        books = fetch_books()
        print(f"Fetched {len(books)}; inserted {save_books(books)} new records.")
        display_books()
    except (requests.RequestException, ValueError, sqlite3.Error) as exc:
        raise SystemExit(f"Task 1 failed: {exc}") from exc

if __name__ == "__main__":
    main()
