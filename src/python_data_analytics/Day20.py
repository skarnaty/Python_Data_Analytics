import pandas as pd
rows = [
    (1, "Ravi Kumar", "Machining", "₹ 32,000", "2019-04-01"), (2, "Meena Iyer", "Office", "41000", "2018-07-15"),
    (3, "Arjun Rao", "machining ", "24k", "2024-01-10"), (4, "Sunita Das", "Assembly", "22000", None),
    (5, "Imran Khan", "MACHINING", "28000", "2020-02-20"), (6, "Lakshmi N", None, "30,000", "2021-09-01"),
    (3, "Arjun Rao", "Machining", "25000", "2024-01-10"), (7, "Vijay Patil", "Assembly ", "twenty-one", "2025-02-14"),
    (8, "Divya S", "Stores", "19000", "2025-08-01"), (9, "Kiran Reddy", "Machining", "36000", None),
]
pd.DataFrame(rows, columns=["emp_id", "name", "department", "salary", "joined_on"]).to_csv("pinnacle_employees.csv", index=False)
print("Made pinnacle_employees.csv")

df = pd.read_csv("pinnacle_employees.csv")
log = []
before = len(df)

# 1. Standardise department names: trim spaces, same capitals
old = df["department"].copy()
df["department"] = df["department"].str.strip().str.title()
log.append(("standardise department", int((old != df["department"]).sum() - old.isna().sum())))

# 2. Salaries to numbers: remove the rupee sign, commas and spaces; 24k -> 24000
s = df["salary"].astype(str).str.replace("₹", "", regex=False).str.replace(",", "").str.strip()
s = s.str.replace(r"^(\d+)k$", lambda m: str(int(m.group(1)) * 1000), regex=True)
df["salary"] = pd.to_numeric(s, errors="coerce")
failed = df[df["salary"].isna()]
log.append(("salary to number - failed", len(failed)))
print("Could not convert:", failed[["emp_id", "name"]].values.tolist())

# 3. Remove repeated employee IDs, keep the last (most recent) row
df = df.drop_duplicates(subset="emp_id", keep="last")
log.append(("remove duplicate emp_id", before - len(df)))

# 4. Blanks: department -> Unassigned; flag missing joining dates
log.append(("fill blank department", int(df["department"].isna().sum())))
df["department"] = df["department"].fillna("Unassigned")
df["joined_missing"] = df["joined_on"].isna()
log.append(("flag missing joined_on", int(df["joined_missing"].sum())))

df.to_csv("pinnacle_clean.csv", index=False)
pd.DataFrame(log, columns=["step", "rows"]).to_csv("cleaning_log.csv", index=False)
print(pd.DataFrame(log, columns=["step", "rows"]))
print("Rows before:", before, "after:", len(df))