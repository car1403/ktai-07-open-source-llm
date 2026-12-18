# 확인 답안: 먼저 직접 시도한 뒤 코드를 읽어 비교합니다.
# 모델 생성 답안은 False로 남겼습니다. 실제 확인 시 학생이 True로 바꿉니다.
from beginner_model import read_cases
DATA_FILE = "data/sample-test.jsonl"  # 06 자료는 data/from-06/test.jsonl로 바꿉니다.
rows = read_cases(DATA_FILE)
row = rows[0]  # 첫 번째 문의 한 건입니다.
print("문의 ID:", row["id"])
print("모델에 보낼 문의:", row["message"])
print("사람의 비교 기준:", row["category"])
