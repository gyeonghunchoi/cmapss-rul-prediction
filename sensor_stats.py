import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("data/CMAPSSData/train_FD001.txt", sep=r"\s+", header=None)
columns = ["unit", "cycle", "os1", "os2", "os3"]
sensors = []

for i in range(1,22):
    columns.append(f"s{i}")
df.columns = columns
df["max_cycle"] = df.groupby("unit")["cycle"].transform("max")
df["RUL"] = df["max_cycle"] - df["cycle"]
df = df.drop(columns=["max_cycle"])

for j in range(1,22):
    sensors.append(f"s{j}")

stds = df[sensors].std()
stds = stds.sort_values()
print(df["s6"].unique())
print(stds)

print(df[df["s6"] == 21.6]["RUL"].describe())