import pandas as pd
rows = [
    ("V001", "2026-01-05", "Cleaning", "800", "Anita"), ("V002", "2026-01-07", "Filling", "1,500", "Bala"),
    ("V003", "2026-01-09", "Root canal", "6000", None), ("V004", "2026-01-12", "Cleaning", "800", "Dinesh"),
    ("V005", None, "Crown", "9000", "Esha"), ("V006", "2026-02-02", "Filling", "₹1500", "Farid"),
    ("V007", "2026-02-10", "Cleaning", "800", None), ("V008", "2031-02-14", "Whitening", "4000", "Hari"),
    ("V009", "2026-02-20", "Cleaning", "800", "Isha"), ("V010", "2016-03-01", "Filling", "1500", "Jaya"),
]
pd.DataFrame(rows, columns=["visit_id", "visit_date", "treatment", "fee", "patient"]).to_csv("bright_smile_visits.csv", index=False)
print("Made bright_smile_visits.csv")

df = pd.read_csv("bright_smile_visits.csv")
print("Shape:", df.shape)
df.info()
print("Sum: ",df.isna().sum())
print("Head ",df.head())
print("Tail: ",df.tail())
dates = pd.to_datetime(df["visit_date"])
print("Earliest:", dates.min().date(), "Latest:", dates.max().date())
print(df[(dates < "2018-01-01") | (dates > "2026-12-31")])