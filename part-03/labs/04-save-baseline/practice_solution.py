# 확인 답안: 먼저 직접 시도한 뒤 코드를 읽어 비교합니다.
# 모델 생성 답안은 False로 남겼습니다. 실제 확인 시 학생이 True로 바꿉니다.
from beginner_model import save_examples
DATA_FILE = "data/sample-test.jsonl"
RUN_COUNT = 2
USE_REAL_MODEL = False
path = save_examples(DATA_FILE, RUN_COUNT, live=USE_REAL_MODEL)
print("완료 파일:", path.name)
