# 같은 폴더의 준비 파일에서 모델·데이터 함수를 가져옵니다. import만으로 다운로드하지 않습니다.
from model_tools import make_prompt, load_tokenizer, load_model, generate_label, use_live_model
# 오늘 바꿀 곳: 문의 한 문장입니다.
QUESTION = "로그인 비밀번호가 기억나지 않아요."
print("입력:", make_prompt(QUESTION))
if use_live_model():
    tokenizer = load_tokenizer()
    model = load_model()
    answer = generate_label(tokenizer, model, QUESTION)
    print("실제 응답:", answer)
else:
    print("고정 예시: 배송")
    print("질문을 바꿔도 데모는 추론하지 않습니다. 실제 실행은 --live입니다.")
