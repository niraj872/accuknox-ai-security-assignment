from contextlib import contextmanager
import csv, re, sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "outputs" / "users.db"
EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@contextmanager
def database_connection(db_path):
    con = sqlite3.connect(db_path)
    try:
        with con:
            yield con
    finally:
        con.close()


def initialize_database(db_path=DB_PATH):
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with database_connection(db_path) as con:
        con.execute("""CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)""")

def import_users(csv_path: Path, db_path=DB_PATH) -> tuple[int,int]:
    if not csv_path.is_file():
        raise FileNotFoundError(csv_path)
    valid, skipped = [], 0
    with csv_path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or not {"name","email"}.issubset(reader.fieldnames):
            raise ValueError("CSV headers must include name,email")
        for row in reader:
            name = (row.get("name") or "").strip()
            email = (row.get("email") or "").strip().lower()
            if not name or not EMAIL.match(email):
                skipped += 1
            else:
                valid.append((name,email))
    initialize_database(db_path)
    with database_connection(db_path) as con:
        before = con.total_changes
        con.executemany("INSERT OR IGNORE INTO users(name,email) VALUES (?,?)", valid)
        inserted = con.total_changes - before
    skipped += len(valid) - inserted
    return inserted, skipped

def display_users(db_path=DB_PATH):
    with database_connection(db_path) as con:
        rows = con.execute("SELECT id,name,email FROM users ORDER BY id").fetchall()
    for row in rows:
        print(row)
    return rows

def main():
    csv_file = Path(__file__).parent / "data" / "users.csv"
    try:
        inserted, skipped = import_users(csv_file)
        print(f"Imported {inserted}; skipped {skipped} invalid/duplicate rows.")
        display_users()
    except (OSError, ValueError, sqlite3.Error) as exc:
        raise SystemExit(f"Task 3 failed: {exc}") from exc

if __name__ == "__main__":
    main()
