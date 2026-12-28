# Flagship review: end-to-end pipeline, analysis stage shown here.
"""Exploratory data analysis with pandas on synthetic sales data."""
import numpy as np, pandas as pd
rng = np.random.default_rng(7)
df = pd.DataFrame({"city": rng.choice(["Tehran","Shiraz","Isfahan"], 500),
                   "amount": rng.gamma(2, 60, 500).round(2),
                   "returns": rng.choice([0,1], 500, p=[0.92,0.08])})
print(df.groupby("city").agg(orders=("amount","size"), revenue=("amount","sum"),
                              avg=("amount","mean"), return_rate=("returns","mean")).round(2))
print("correlation amount vs returns:", round(df["amount"].corr(df["returns"]),3))
