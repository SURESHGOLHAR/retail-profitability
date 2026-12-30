"""Rebuild the demonstration from deterministic synthetic records."""
from pathlib import Path
import sqlite3
import json
import numpy as np
import pandas as pd

root = Path(__file__).resolve().parent
rng = np.random.default_rng(2027)
n = 5000
pick = lambda values: rng.choice(values, n)
dates = pd.Timestamp("2025-01-01") + pd.to_timedelta(rng.integers(365, size=n), unit="D")
df = pd.DataFrame({"id": np.arange(1, n+1), "month": dates.strftime("%Y-%m"),
                   "event_date": dates.strftime("%Y-%m-%d")})

df["area"] = pick(["West","South","East","North"])
df["category"] = pick(["Furniture","Technology","Stationery"])
df["discount"] = pick([0,10,20,30])
df["band"] = df.discount.astype(str) + "%"
df["gross"] = rng.integers(10,500,n)*100
df["sales"] = df.gross*(100-df.discount)//100
cost_pct = df.category.map({"Furniture":82,"Technology":74,"Stationery":63}) + rng.integers(-8,9,n)
df["cost"] = df.gross*cost_pct//100
df["profit"] = df.sales-df.cost

# Inject repeat exports and inconsistent whitespace to exercise cleaning.
raw = pd.concat([df, df.iloc[:25]], ignore_index=True)
raw.loc[:99, "area"] = " " + raw.loc[:99, "area"] + " "
raw.to_csv(root / "raw.csv", index=False)
clean = pd.read_csv(root / "raw.csv").drop_duplicates()
clean["area"] = clean.area.str.strip()
clean = clean.drop_duplicates("id")
assert len(clean) == n and clean.id.is_unique and clean.area.str.len().min() > 0
assert pd.to_datetime(clean.event_date).dt.strftime("%Y-%m").equals(clean.month)
assert (clean.sales-clean.cost == clean.profit).all()
clean.to_csv(root / "facts.csv", index=False)
with sqlite3.connect(":memory:") as db:
    clean.to_sql("facts", db, index=False)
    for i, query in enumerate((root / "analysis.sql").read_text().strip().rstrip(";").split(";"), 1):
        result = pd.read_sql_query(query, db)
        assert not result.empty
        result.to_csv(root / f"summary_{i}.csv", index=False)
        print(result.head().to_string(index=False))
page = (root / "template.html").read_text(encoding="utf8")
(root / "dashboard.html").write_text(page.replace("/*DATA*/[]", clean.to_json(orient="records")), encoding="utf8")
