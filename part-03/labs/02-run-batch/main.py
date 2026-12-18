# 같은 폴더의 준비 파일에서 모델·데이터 함수를 가져옵니다. import만으로 다운로드하지 않습니다.
from model_tools import ROOT, read_test_rows, load_tokenizer, load_model, generate_label, use_live_model
DATA_FILE = "data/sample-test.jsonl"
# 오늘 바꿀 곳: 먼저 실행할 문의 수입니다.
RUN_COUNT = 1
# 개수는 1 이상의 정수입니다. 0·음수·문자열은 먼저 안내하고 종료합니다.
if type(RUN_COUNT) is not int or RUN_COUNT < 1:
    raise SystemExit("RUN_COUNT에는 1 이상의 정수를 입력하세요.")
rows = read_test_rows(ROOT / DATA_FILE)
live = use_live_model()  # True/False로 실제 실행과 데모를 나눕니다.
if live:
    tokenizer = load_tokenizer()
    model = load_model()
for row in rows[:RUN_COUNT]:
    if live:
        answer = generate_label(tokenizer, model, row["message"])
    else:
        answer = "요금"  # 저장 형식 확인용 고정 예시입니다.
    print(row["id"], "정답:", row["category"], "응답:", answer)
if not live:
    print("고정 데모입니다. 모델 성능을 계산하지 않습니다.")
