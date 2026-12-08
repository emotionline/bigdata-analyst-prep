# 고객의 가입 여부를 맞히는 RandomForest 모형을 만들고, 학습에 쓰지 않은 고객에서 정확도를 확인합니다.
#
# 자료 나누기
# subscribe는 정답(0: 미가입, 1: 가입), record_id는 행 식별자입니다.
# y는 train['subscribe'], X는 train에서 record_id와 subscribe를 제외한 모든 열로 만드세요.
# X와 y를 함께 train_test_split으로 학습용 75%, 검증용 25%로 나누세요.
# test_size=0.25, random_state=42로 지정하고 X_train, X_valid, y_train, y_valid 순서로 받으세요.
# 정답 비율을 유지하도록 stratify=y를 지정하세요.
#
# 입력 준비
# X_train의 숫자 열별 중앙값으로 X_train과 X_valid의 숫자 결측값을 채우세요.
# 숫자 결측값을 채운 뒤 X_train의 숫자 열별 1%·99% 분위수를 구하세요.
# X_train과 X_valid의 숫자 열을 이 범위로 clip하세요. 행은 삭제하지 마세요.
# X_train과 X_valid의 문자 결측값은 'unknown'으로 채우세요.
# X_train과 X_valid의 문자 열을 각각 pd.get_dummies(..., dtype=int, drop_first=False)로 원핫 인코딩하세요.
# X_valid를 X_train의 열 이름·순서에 맞추고, 없는 열은 0으로 채우세요.
#
# 모형 학습과 확인
# 모델 설정: RandomForestClassifier(n_estimators=70, max_depth=6, min_samples_leaf=3, random_state=42, n_jobs=1)
# X_train·y_train으로 학습하고 X_valid를 예측해 y_valid와 비교하세요.
# 검증 정확도를 round(..., 4)로 출력하세요.
# 나머지 모델 옵션은 기본값입니다. 최종 출력값만 반올림하세요.

import pandas as pd
train = pd.read_csv('/data/p19_train.csv')

y = train['subscribe']
X = train.drop(columns = ['record_id', 'subscribe'])

from sklearn.model_selection import train_test_split

X_train, X_valid, y_train, y_valid = train_test_split(X, y, test_size = 0.25, random_state=42, stratify = y)

# print(X_train.columns)
# print(X_train.info())
# print(X_train.isna().sum())

num_cols = ['age', 'income', 'visits']
med = X_train[num_cols].median()
X_train[num_cols] = X_train[num_cols].fillna(med)
X_valid[num_cols] = X_valid[num_cols].fillna(med)

lower = X_train[num_cols].quantile(0.01)
upper = X_train[num_cols].quantile(0.99)

X_train[num_cols] = X_train[num_cols].clip(lower, upper, axis=1)
X_valid[num_cols] = X_valid[num_cols].clip(lower, upper, axis=1)

cat_cols = ['region', 'channel']
X_train[cat_cols] = X_train[cat_cols].fillna('unknown')
X_valid[cat_cols] = X_valid[cat_cols].fillna('unknown')

X_train = pd.get_dummies(X_train, columns=cat_cols, dtype=int, drop_first=False)
X_valid = pd.get_dummies(X_valid, columns=cat_cols, dtype=int, drop_first=False)

X_valid = X_valid.reindex(columns=X_train.columns, fill_value=0)

from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(n_estimators=70, max_depth=6, min_samples_leaf=3, random_state=42, n_jobs=1)

model.fit(X_train, y_train)
pred = model.predict(X_valid)

from sklearn.metrics import accuracy_score

acc = accuracy_score(y_valid, pred)
print(round(acc, 4))
