import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("data/synthetic_all.csv")
assert len(df) == 1000, "Expected 1000 rows. Run merge_data.py first."

train = df[df["id"] > 200]
rest = df[df["id"] <= 200]

validation, test = train_test_split(
    rest, test_size=100, stratify=rest["priority"], random_state=42
)

assert not set(validation["id"]) & set(test["id"])

for name, part in [("train", train), ("validation", validation), ("test", test)]:
    part.to_csv(f"data/{name}.csv", index=False)
    print(name, len(part), part["priority"].value_counts().to_dict())