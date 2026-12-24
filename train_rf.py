import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import root_mean_squared_error

df = pd.read_csv("data/CMAPSSData/train_FD001.txt", sep=r"\s+", header=None)
columns = ["unit", "cycle", "os1", "os2", "os3"]
sensors = ["s2", "s3", "s4", "s7", "s8", "s9", "s11", "s12", "s13", "s14", "s15", "s17", "s20", "s21"]

for i in range(1,22):
    columns.append(f"s{i}")
df.columns = columns
df["max_cycle"] = df.groupby("unit")["cycle"].transform("max")
df["RUL"] = df["max_cycle"] - df["cycle"]
df = df.drop(columns=["max_cycle"])
RUL_CAP = 125
df["RUL_capped"] = df["RUL"].clip(upper=RUL_CAP)


units = df["unit"].unique()
rng = np.random.default_rng(42)
val_units = rng.choice(units, size=20, replace=False)

is_val = df["unit"].isin(val_units)
val_df = df[is_val]
train_df = df[~is_val]

X_train = train_df[sensors]
y_train = train_df["RUL_capped"]
X_val = val_df[sensors]
y_val = val_df["RUL_capped"]

print(X_train.shape, y_train.shape)
print(X_val.shape, y_val.shape)

model = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)

y_pred = model.predict(X_val)

print("예측:", y_pred[:10].round(1))
print("정답:", y_val.values[:10])

rmse = root_mean_squared_error(y_val, y_pred)
print("랜덤포레스트 RMSE:", round(rmse, 2))
baseline_pred = np.full(len(y_val), y_train.mean())
baseline_rmse = root_mean_squared_error(y_val, baseline_pred)
print("평균값만 찍는 모델 RMSE:", round(baseline_rmse, 2))