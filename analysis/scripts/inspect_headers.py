"""Print spreadsheet column headers only (never prints respondent data)."""
from pathlib import Path
import argparse
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUT = ROOT / "data" / "private" / "responses.xlsx"

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
args = parser.parse_args()
if not args.input.exists():
    raise SystemExit(f"Workbook not found: {args.input}")
headers = pd.read_excel(args.input, sheet_name=0, nrows=0, engine="openpyxl").columns
print("Spreadsheet headers (no response rows read):")
for i, header in enumerate(headers, 1):
    print(f"{i:02d}. {header}")
