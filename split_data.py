import numpy as np
import pandas as pd

df = pd.read_csv("data/CMAPSSData/train_FD001.txt", sep=r"\s+", header=None)
columns = ["unit", "cycle", "os1", "os2", "os3"]
sensors = ["s2", "s3", "s4", "s7", "s8", "s9", "s11", "s12", "s13", "s14", "s15", "s17", "s20", "s21"]

for i in range(1,22):
    columns.append(f"s{i}")
df.columns = columns
df["max_cycle"] = df.groupby("unit")["cycle"].transform("max")
df["RUL"] = df["max_cycle"] - df["cycle"]
df = df.drop(columns=["max_cycle"])

units = df["unit"].unique()
rng = np.random.default_rng(42)
val_units = rng.choice(units, size=20, replace=False)

is_val = df["unit"].isin(val_units)
val_df = df[is_val]
train_df = df[~is_val]

print("검증 엔진:", sorted(val_units))
print("학습 엔진 수:", train_df["unit"].nunique(), "/ 줄 수:", len(train_df))
print("검증 엔진 수:", val_df["unit"].nunique(), "/ 줄 수:", len(val_df))