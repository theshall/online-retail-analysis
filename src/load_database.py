from pathlib import Path
import sqlite3
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
CSV_FILE = ROOT / "data" / "processed" / "retail_clean.csv"
DB_FILE = ROOT / "outputs" / "retail.db"
df = pd.read_csv(CSV_FILE, parse_dates=["invoice_date"])
DB_FILE.parent.mkdir(parents=True, exist_ok=True)
with sqlite3.connect(DB_FILE) as connection:
    df.to_sql("sales_lines", connection, if_exists="replace", index=False)
    connection.execute(
        "CREATE INDEX IF NOT EXISTS idx_sales_date "
        "ON sales_lines(invoice_date)"
    )
    connection.execute(
    "CREATE INDEX IF NOT EXISTS idx_sales_invoice "
    "ON sales_lines(invoice_no)"
    )
print(f"Banco criado: {DB_FILE}")
print(f"Linhas carregadas: {len(df):,}")