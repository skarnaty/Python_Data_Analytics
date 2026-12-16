import pandas as pd
sales = pd.DataFrame({
    "order_id": range(1, 13),
    "customer_id": [1, 2, 1, 3, 4, 2, 4, 3, 1, 5, 2, 5],
    "region": ["South", "South", "South", "North", "West", "South", "West", "North", "South", "North", "South", "North"],
    "order_date": pd.to_datetime(["2026-06-03", "2026-07-11", "2026-07-19", "2026-08-02", "2026-08-09", "2026-08-21",
                                  "2026-08-28", "2026-09-04", "2026-09-13", "2026-09-18", "2026-09-25", "2026-09-29"]),
    "amount": [4200, 12500, 3100, 27000, 8600, 15800, 4900, 31500, 2700, 6400, 9900, 22000],
})
customers = pd.DataFrame({"customer_id": [1, 2, 3, 4, 5],
                          "name": ["Sri Silks", "Lakshmi Stores", "Kavya Boutique", "Om Traders", "Ganesh Cloth"],
                          "segment": ["retail", "wholesale", "online", "wholesale", "retail"]})
print("Sales rows before merge:", len(sales))
merged = sales.merge(customers, on="customer_id", how="left")
print("Rows after merge:", len(merged))
last3 = merged[merged["order_date"] >= "2026-07-01"]
table = last3.groupby(["region", "segment"], as_index=False)["amount"].sum()
print(table)
print("Check:", table["amount"].sum(), "=", last3["amount"].sum())
top = merged.groupby("name", as_index=False)["amount"].sum().sort_values("amount", ascending=False).head(10)
print(top)
aug = merged[merged["order_date"].dt.month == 8]; sep = merged[merged["order_date"].dt.month == 9]
stacked = pd.concat([aug, sep], ignore_index=True)
print("August", len(aug), "+ September", len(sep), "=", len(stacked))