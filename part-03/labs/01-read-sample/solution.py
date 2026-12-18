# 같은 폴더의 준비 파일에서 모델·데이터 함수를 가져옵니다. import만으로 다운로드하지 않습니다.
from model_tools import ROOT, read_test_rows, make_prompt
# 06 자료가 준비되면 교재에 따라 data/from-06/test.jsonl로 바꿉니다.
DATA_FILE = "data/sample-test.jsonl"
# 오늘 바꿀 곳: 화면에서 확인할 문의 수입니다.
SHOW_COUNT = 2
# 개수는 1 이상의 정수입니다. 0·음수·문자열은 먼저 안내하고 종료합니다.
if type(SHOW_COUNT) is not int or SHOW_COUNT < 1:
    raise SystemExit("SHOW_COUNT에는 1 이상의 정수를 입력하세요.")
rows = read_test_rows(ROOT / DATA_FILE)
# [:SHOW_COUNT]는 목록 앞에서 지정한 개수만 고릅니다.
for row in rows[:SHOW_COUNT]:
    print("문의 ID:", row["id"])
    print("입력:", make_prompt(row["message"]))
    print("사람 정답:", row["category"])
