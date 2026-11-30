"""Marketing Campaign Analysis — Zohan Rind"""
import pandas as pd
data = [
    {"channel":"Facebook","spend":500,"clicks":2500,"customers":50},
    {"channel":"Google","spend":800,"clicks":4000,"customers":120},
    {"channel":"Email","spend":100,"clicks":1800,"customers":90},
    {"channel":"Instagram","spend":300,"clicks":2200,"customers":40},
]
df = pd.DataFrame(data)
df["ctr"] = df["clicks"] / 10000
df["conversion"] = df["customers"] / df["clicks"]
df["cost_per_customer"] = df["spend"] / df["customers"]
print(df.sort_values("cost_per_customer"))
print("\nBest ROI:", df.sort_values("cost_per_customer").iloc[0]["channel"])
