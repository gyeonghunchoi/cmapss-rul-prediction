import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("data/CMAPSSData/train_FD001.txt", sep=r"\s+", header=None)
columns = ["unit", "cycle", "os1", "os2", "os3"]

for i in range(1,22):
    columns.append(f"s{i}")
df.columns = columns
df["max_cycle"] = df.groupby("unit")["cycle"].transform("max")
df["RUL"] = df["max_cycle"] - df["cycle"]
df = df.drop(columns=["max_cycle"])

RUL_CAP = 125
df["RUL_capped"] = df["RUL"].clip(upper=RUL_CAP)

engine = df[df["unit"] == 1]

plt.plot(engine["cycle"], engine["RUL_capped"], label="RUL_capped", alpha=0.5)
plt.plot(engine["cycle"], engine["RUL"], label="RUL", alpha=0.5)
plt.title(f"Engine 1: RUL vs capped RUL (cap={RUL_CAP})")
plt.legend()
plt.xlabel("cycle")
plt.ylabel("RUL(cycles)")
plt.tight_layout()
plt.savefig("figures/engine1_RUL_cap.png")
