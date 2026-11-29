import pandas as pd

df = pd.read_csv("leads.csv")
df = df.drop_duplicates()
today = pd.Timestamp("2026-11-28")

df["website"] = df["website"].fillna("").str.strip() 
df = df[df["website"] != ""]
df["signal_date"] = pd.to_datetime(df["signal_date"], errors="coerce")
df = df.dropna(subset=["signal_date"])
df = df[df["signal_date"] <= today]
df["country"] = df["country"].fillna("").str.strip().str.lower()
df["industry"] = df["industry"].fillna("").str.strip().str.lower()
days = (today - df["signal_date"]).dt.days
df["score"] = ((days <= 30) * 40
               + days.between(31, 90) * 20
               + df["industry"].isin(["automotive", "real_estate", "luxury", "fintech"]) * 30
               + df["country"].isin(["uae", "uk", "usa", "saudi arabia"]) * 30)
df = df.sort_values("score", ascending=False)
print(df.head(5))