# 준비 함수는 실행 옵션과 토크나이저 로딩을 담당합니다.
# 같은 폴더의 준비 파일에서 모델·데이터 함수를 가져옵니다. import만으로 다운로드하지 않습니다.
from model_tools import load_tokenizer, use_live_model
# 오늘 바꿀 곳: 비교할 문장입니다.
QUESTION = "Where is my order?"
live = use_live_model()  # True/False로 실제 실행과 데모를 나눕니다.  # --live가 있으면 True, 없으면 False입니다.
if live:
    tokenizer = load_tokenizer()
    ids = tokenizer.encode(QUESTION, add_special_tokens=False)
    restored = tokenizer.decode(ids)
    print("문자 수:", len(QUESTION))
    print("토큰 수:", len(ids))
    print("토큰 ID:", ids)
    print("복원:", restored)
else:
    print("데모 문자 수:", len(QUESTION))
    print("실제 토큰 확인은 --live로 실행합니다. 데모 토큰 수는 만들지 않습니다.")
