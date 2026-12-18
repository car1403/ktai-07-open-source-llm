# json은 저장한 JSON 한 줄을 딕셔너리로 읽는 Python 기본 기능입니다.
import json
# 같은 폴더의 준비 파일에서 모델·데이터 함수를 가져옵니다. import만으로 다운로드하지 않습니다.
from model_tools import ROOT, run_baseline, use_live_model
DATA_FILE = "data/sample-test.jsonl"
# 오늘 바꿀 곳: 저장 후 다시 보여 줄 결과 수입니다. 실행하는 문의 수와 다릅니다.
SHOW_COUNT = 1
# 개수는 1 이상의 정수입니다. 0·음수·문자열은 먼저 안내하고 종료합니다.
if type(SHOW_COUNT) is not int or SHOW_COUNT < 1:
    raise SystemExit("SHOW_COUNT에는 1 이상의 정수를 입력하세요.")
live = use_live_model()  # True/False로 실제 실행과 데모를 나눕니다.
path = run_baseline(ROOT / DATA_FILE, live)
print("다시 읽은 결과:")
lines = path.read_text(encoding="utf-8").splitlines()
for line in lines[:SHOW_COUNT]:
    record = json.loads(line)
    print(record["id"], record["mode"], record["expected"], record["answer"])
