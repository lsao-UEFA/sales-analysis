"""Summarise sales by region and save a chart."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

out = Path("output")
out.mkdir(exist_ok=True)

df = pd.read_csv("data/sales.csv", parse_dates=["order_date"])
df = df[~df["customer_id"].str.startswith("TEST")]

summary = (df.groupby("region", as_index=False)["amount"].sum()
             .sort_values("amount", ascending=False))
summary.to_csv(out / "summary.csv", index=False)

ax = summary.plot.bar(x="region", y="amount", legend=False, title="Revenue by region")
ax.set_ylabel("Revenue")
plt.tight_layout()
plt.savefig(out / "revenue_by_region.png")

print(summary.to_string(index=False))
print(f"pandas {pd.__version__} - outputs written to {out}/")
