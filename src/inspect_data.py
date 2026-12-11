from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = ROOT / "data" / "raw" / "Online Retail.xlsx"
df = pd.read_excel(RAW_FILE)
print(f"Dimensões: {df.shape[0]:,} linhas, {df.shape[1]} colunas")
print("\nPrimeiras cinco linhas")
print(df.head().to_string(index=False))
print("\nTipos de dados")
print(df.dtypes)
print("\nValores ausentes por coluna")
print(df.isna().sum())
cancelled = (
df["InvoiceNo"].astype("string")
.str.upper().str.startswith("C").fillna(False)
)
print(f"\nLinhas com fatura cancelada: {cancelled.sum():,}")
print(f"Linhas duplicadas exatas para investigar: {df.duplicated().sum():,}")