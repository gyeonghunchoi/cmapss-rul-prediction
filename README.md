# CMAPSS RUL Prediction
RUL 수치를 통한 열화 및 수명 예측 프로젝트

## 프로젝트 설명
NASA에서 제공한 터보팬 엔진 열화 데이터셋(C-MAPSS)에서 여러 운용 설정과 센서 값들을 통해 엔진의 수명을 예측한다. 잔여 유효 수명(RUL)은 max_cycle - cycle로 계산되며, 센서 값을 입력으로 받아 RUL을 예측하는 모델을 만들고자 한다.

## 데이터
C-MAPSS FD001: 엔진 100대, 센서 21개의 데이터

다운로드 링크: https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/

출처: A. Saxena and K. Goebel (2008). "Turbofan Engine Degradation Simulation Data Set", NASA Prognostics Data Repository, NASA Ames Research Center, Moffett Field, CA

## 센서 값
| 번호 | 이름 | 사용 여부 |
|---|---|---|
| s1 | Total temperature at fan inlet | 제외 (운전 조건이 정하는 값) |
| s2 | Total temperature at LPC outlet | 사용 |
| s3 | Total temperature at HPC outlet | 사용 |
| s4 | Total temperature at LPT outlet | 사용 |
| s5 | Pressure at fan inlet | 제외 (운전 조건이 정하는 값) |
| s6 | Total pressure in bypass-duct | 제외 (정보가 거의 없음) |
| s7 | Total pressure at HPC outlet | 사용 |
| s8 | Physical fan speed | 사용 |
| s9 | Physical core speed | 사용 (비교 예정) |
| s10 | Engine pressure ratio (P50/P2) | 제외 (운전 조건이 정하는 값) |
| s11 | Static pressure at HPC outlet | 사용 |
| s12 | Ratio of fuel flow to Ps30 | 사용 |
| s13 | Corrected fan speed | 사용 |
| s14 | Corrected core speed | 사용 (비교 예정) |
| s15 | Bypass Ratio | 사용 |
| s16 | Burner fuel-air ratio | 제외 (운전 조건이 정하는 값) |
| s17 | Bleed Enthalpy | 사용 |
| s18 | Demanded fan speed | 제외 (목표값) |
| s19 | Demanded corrected fan speed | 제외 (목표값) |
| s20 | HPT coolant bleed | 사용 |
| s21 | LPT coolant bleed | 사용 |

## 분석 내용
- 센서 21개 중 7개(s1, s5, s6, s10, s16, s18, s19)는 100대 전체의 표준편차가 0이거나 0에 가까워 제외함. 
  - s18, s19는 목표값, s1·s5·s10·s16은 운전 조건(FD001은 1개)이 정하는 값으로 해석됨.
  - s6은 두 값만 나타나며, 고장 직전 구간에서는 변화가 없어 예측에 도움이 되지 않음.

![x축:cycle, y축:센서 값](figures/engine1_all_sensors.png)

- 100대 엔진을 모두 고장 시점에 맞춰 RUL값을 정렬하여 센서 패턴이 겹침을 확인.

![100대 엔진 센서-RUL](figures/all_sensors_rul.png)

- s9, s14는 고장 직전 센서값이 엔진마다 다른 방향으로 움직이기 때문에 모델링 과정에서 포함 케이스와 제외 케이스를 비교할 예정.
- RUL 상한은 센서들이 RUL 100~200 근처부터 유의미하게 꺾이기 시작해서 125로 정했고, 선행 연구에서 많이 쓰는 값이라 결과 비교도 가능함.

![기존 RUL과 RUL 상한 적용 비교](figures/engine1_RUL_cap.png)


## 제어 관점에서 본 센서
목표값 센서(s18, s19)는 센서 값이 일정하여 열화가 보이지 않고, 목표를 맞추느라 변하는 센서(예: 온도 센서인 s3,s4, 연료 비율인 s12 등)에서 열화가 관측됨.

발전 터빈에서도 같은 출력을 유지하려고 배기 온도가 오르는 등의 비슷한 현상이 발생함.

## 이후 계획
1. 랜덤포레스트·XGBoost로 기본 모델 제작 후 RMSE로 평가. 이후 LSTM·1D-CNN같은 시계열 모델과 비교 시행
2. s9·s14를 포함/제외, RUL 상한을 125/150으로 조정하여 비교 실험
3. 예측한 RUL이 일정 값 이하가 되면 정비하는 규칙 설정 후 "고장 후 수리"와 "예지 정비"의 비용 비교

일정: 2026년 12월 말 ~ 2027년 1월

## 파일목록
- `/figures`
  - `all_sensors_rul.png`: 100개 엔진 속 각 센서들의 RUL-센서값 그래프를 겹쳐서 그림
  - `engine1_RUL_cap.png`: RUL 상한(125) 적용, 엔진 1로 원래 RUL과 비교
  - `engine1_all_sensors.png`: 1번 엔진의 cycle-센서값 관찰과 제외 센서 선정
  - `engine1_s2.png`: 1번 엔진 2번 센서의 동향과 노이즈 관찰
  - `s2_all_engines_cycle.png`: RUL 그래프와 비교하여 엔진마다 고장 시점이 다름을 관찰
  - `s2_all_engines_rul.png`: cycle 시작이 아닌 고장 시점을 기준으로 정렬하면 엔진들의 패턴이 겹침
- `all_engines.py`: 100대 엔진에서의 RUL-센서값 그래프
- `load_data.py`: 1번 엔진에서의 cycle-센서값 그래프
- `rul_cap.py`: RUL 상한(125) 적용, 엔진 1로 원래 RUL과 비교
- `sensor_stats.py`: 21개 센서 전체 표준편차 계산, s6값 분포 확인