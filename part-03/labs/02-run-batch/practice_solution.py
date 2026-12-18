# 확인 답안: 먼저 직접 시도한 뒤 코드를 읽어 비교합니다.
# 모델 생성 답안은 False로 남겼습니다. 실제 확인 시 학생이 True로 바꿉니다.
from beginner_model import run_cases
DATA_FILE = "data/sample-test.jsonl"
RUN_COUNT = 2
USE_REAL_MODEL = False
results = run_cases(DATA_FILE, RUN_COUNT, live=USE_REAL_MODEL)
for result in results:
    print(result["id"], result["mode"], "초안:", result["answer"], "사람 기준:", result["expected"])
