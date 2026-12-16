import pandas as pd
import numpy as np
rng = np.random.default_rng(42)
days = pd.date_range("2025-11-01", "2026-10-31", freq="D")
rows = []
for d in days:
    for branch in ["North", "South"]:
        base = 9000 if branch == "North" else 7000
        festive = 1.4 if d.month in (10, 11) else 1.0
        weekend = 1.25 if d.day_of_week >= 5 else 1.0
        rows.append((d.strftime("%d-%m-%Y"), branch, rng.choice(["Grocery", "grocery ", "Dairy", "Snacks", "SNACKS"]),
                     round(base * festive * weekend * rng.uniform(0.8, 1.2))))
df = pd.DataFrame(rows, columns=["date", "branch", "category", "amount"])
df.loc[[10, 200], "date"] = ["31-02-2026", "2026/13/01"]       # two bad dates
df.loc[[50], "amount"] = 200000                                 # one huge bill
df.to_csv("sunita_12_months.csv", index=False)

df = pd.read_csv("sunita_12_months.csv")
df["date"] = pd.to_datetime(df["date"], dayfirst=True, format="%d-%m-%Y", errors="coerce")
print("Dates that failed:", df["date"].isna().sum())
df = df.dropna(subset=["date"])
monthly = df.groupby(df["date"].dt.to_period("M"))["amount"].sum()
print("Strongest month:", monthly.idxmax(), monthly.max())
print("Weakest month:", monthly.idxmin(), monthly.min())
print(df.groupby(df["date"].dt.day_name())["amount"].mean().round(0).sort_values(ascending=False))
print("Category spellings before:", sorted(df["category"].unique()))
df["category"] = df["category"].str.strip().str.title()
print("After:", sorted(df["category"].unique()))
q1, q3 = df["amount"].quantile([0.25, 0.75]); limit = q3 + 3 * (q3 - q1)
print(df[df["amount"] > limit])