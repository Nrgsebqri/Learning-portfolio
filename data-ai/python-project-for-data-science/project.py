"""Dashboard data prep: daily KPI table with 7-day moving average."""
import numpy as np, pandas as pd
rng=np.random.default_rng(9)
df=pd.DataFrame({"day":pd.date_range("2026-12-01",periods=30),"visits":rng.integers(80,220,30)})
df["visits_7d"]=df["visits"].rolling(7).mean().round(1)
print(df.tail(10).to_string(index=False))
