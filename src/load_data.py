import sqlite3
import pandas as pd

df = pd.read_csv("data/synthetic_trial.csv")

con = sqlite3.connect("data/grievio.db")

con.execute("""
    CREATE TABLE IF NOT EXISTS reviews (
        id INTEGER PRIMARY KEY,
        review_text TEXT NOT NULL,
        labels TEXT NOT NULL,
        priority TEXT NOT NULL,
        language TEXT,
        source TEXT
    )
""")

for row in df.itertuples(index=False):
    con.execute(
        "INSERT OR IGNORE INTO reviews VALUES (?, ?, ?, ?, ?, ?)",
        (row.id, row.review_text, row.labels, row.priority, row.language, row.source),
    )

con.commit()

count = con.execute("SELECT COUNT(*) FROM reviews").fetchone()[0]
print("Rows in database:", count)

con.close()