from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = ROOT / "data" / "raw" / "Online Retail.xlsx"
OUT_FILE = ROOT / "data" / "processed" / "retail_clean.csv"
df = pd.read_excel(RAW_FILE)
df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
df = df.rename(columns={
"invoiceno": "invoice_no",
"stockcode": "stock_code",
"invoicedate": "invoice_date",
"unitprice": "unit_price",
"customerid": "customer_id",
})
expected = {
"invoice_no", "stock_code", "description",
"quantity", "invoice_date", "unit_price",
"customer_id", "country",
}
missing_columns = expected - set(df.columns)
if missing_columns:
    raise ValueError(f"Colunas não encontradas: {missing_columns}")
df["invoice_no"] = df["invoice_no"].astype("string").str.strip()
df["stock_code"] = df["stock_code"].astype("string").str.strip()
df["description"] = df["description"].astype("string").str.strip()
df["country"] = df["country"].astype("string").str.strip()
df["invoice_date"] = pd.to_datetime(df["invoice_date"], errors="coerce")
df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
before = len(df)
df = df.dropna(subset=[
    "invoice_no", "stock_code", "invoice_date",
    "quantity", "unit_price",
]).copy()
df = df.loc[df["invoice_no"].ne("") & df["stock_code"].ne("")]
df["description"] = df["description"].fillna("Sem descrição")
df.loc[df["description"].eq(""), "description"] = "Sem descrição"
df["country"] = df["country"].fillna("Desconhecido")
df.loc[df["country"].eq(""), "country"] = "Desconhecido"
customer_numbers = pd.to_numeric(df["customer_id"], errors="coerce")
df["customer_id"] = customer_numbers.map(
    lambda value: None if pd.isna(value) else str(int(value))
)
df["invoice_status"] = (
    df["invoice_no"].str.upper().str.startswith("C")
    .map({True: "cancelled", False: "sale"})
)
df["line_total"] = df["quantity"] * df["unit_price"]
OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUT_FILE, index=False, date_format="%Y-%m-%d %H:%M:%S")
print(f"Linhas removidas por campos essenciais: {before - len(df):,}")
print(f"Linhas guardadas: {len(df):,}")
print(f"Linhas canceladas marcadas: {(df['invoice_status'] == 'cancelled').sum():,}")
print(f"CustomerID ausente, mantido: {df['customer_id'].isna().sum():,}")
print(f"Arquivo criado: {OUT_FILE}")