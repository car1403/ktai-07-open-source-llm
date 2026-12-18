# 기본 실습: 06의 문의와 정답 한 건 읽기
from beginner_model import read_cases
DATA_FILE = "data/sample-test.jsonl"  # 06 자료는 data/from-06/test.jsonl로 바꿉니다.
rows = read_cases(DATA_FILE)
row = rows[0]  # 첫 번째 문의 한 건입니다.
print("문의 ID:", row["id"])
print("모델에 보낼 문의:", row["message"])
print("사람의 비교 기준:", row["category"])
