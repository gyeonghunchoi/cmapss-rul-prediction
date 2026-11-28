import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("data/CMAPSSData/train_FD001.txt", sep=r"\s+", header=None)
columns = ["unit", "cycle", "os1", "os2", "os3"]
sensors = ["s2", "s3", "s4", "s7", "s8", "s9", "s11", "s12", "s13", "s14", "s15", "s17", "s20", "s21"]

for i in range(1,22):
    columns.append(f"s{i}")
df.columns = columns
df["max_cycle"] = df.groupby("unit")["cycle"].transform("max")
df["RUL"] = df["max_cycle"] - df["cycle"]
df = df.drop(columns=["max_cycle"])

fig, axes = plt.subplots(5, 3, figsize=(15,20))
axes = axes.flatten()

for j in range(len(sensors)):
    sensor = sensors[j]
    for u in df["unit"].unique():
        engine = df[df["unit"] == u]
        axes[j].plot(engine["RUL"], engine[sensor], alpha=0.3)
    axes[j].set_xlabel("RUL(cycles)")
    axes[j].set_ylabel(sensor)
    axes[j].invert_xaxis()
    axes[j].set_title(sensor)

plt.tight_layout()
plt.savefig("figures/all_sensors_rul.png")

# 1. 사용할 센서 14개 목록 만들기
# 2. 격자 도화지 만들고 칸을 한 줄로 펴기
# 3. 센서마다 반복:
#    3-1. 엔진마다 반복:
#         - 이 엔진만 고르기
#         - 이 센서 칸에 RUL-센서값 선 그리기
#    3-2. 이 칸 제목 달고, x축 뒤집기
# 4. 간격 정리하고 저장