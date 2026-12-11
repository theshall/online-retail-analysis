from pathlib import Path
import sqlite3
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
DB_FILE = ROOT / "outputs" / "retail.db"
SQL_DIR = ROOT / "sql"
TABLES_DIR = ROOT / "outputs" / "tables"
TABLES_DIR.mkdir(parents=True, exist_ok=True)
with sqlite3.connect(DB_FILE) as connection:
    for sql_file in sorted(SQL_DIR.glob("*.sql")):
        query = sql_file.read_text(encoding="utf-8")
        result = pd.read_sql_query(query, connection)
        csv_file = TABLES_DIR / f"{sql_file.stem}.csv"
        result.to_csv(csv_file, index=False)
        print(f"{sql_file.name}: {result.shape[0]} linha(s) -> {csv_file.name}")