# 기본 실습: 한 건에서 두 건으로 늘리기
from beginner_model import run_cases
DATA_FILE = "data/sample-test.jsonl"
RUN_COUNT = 1
USE_REAL_MODEL = False
results = run_cases(DATA_FILE, RUN_COUNT, live=USE_REAL_MODEL)
for result in results:
    print(result["id"], result["mode"], "초안:", result["answer"], "사람 기준:", result["expected"])
