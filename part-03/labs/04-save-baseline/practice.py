# 기본 실습: 준비된 함수로 기준 결과 저장하기
from beginner_model import save_examples
DATA_FILE = "data/sample-test.jsonl"
RUN_COUNT = 2
USE_REAL_MODEL = False
path = save_examples(DATA_FILE, RUN_COUNT, live=USE_REAL_MODEL)
print("완료 파일:", path.name)
