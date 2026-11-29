import glob
import pandas as pd

LABELS = {"booking/payment", "refund/cancellation", "operator service",
          "customer support", "app bug", "praise/other"}

files = ["data/synthetic_trial.csv"] + sorted(glob.glob("data/batches/*.csv"))
df = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
print("Rows read:", len(df))

df = df.dropna(subset=["review_text", "labels", "priority", "language"])
good_labels = df["labels"].apply(lambda x: set(x.split(";")) <= LABELS)
good_priority = df["priority"].isin(["high", "normal"])
df = df[good_labels & good_priority]
print("Rows with valid values:", len(df))

key = df["review_text"].str.lower().str.replace(r"[^a-z0-9]+", " ", regex=True).str.strip()
df = df[~key.duplicated()].copy()
print("Rows after removing repeats:", len(df))

df["id"] = range(1, len(df) + 1)
df["source"] = "synthetic"
columns = ["id", "review_text", "labels", "priority", "language", "source"]
df[columns].to_csv("data/synthetic_all.csv", index=False)