# 기본 실습: 문의와 지시 붙이기
QUESTION = "비밀번호를 잊었어요."
instruction = "요금, 배송, 계정 중 하나만 답하세요."
prompt = instruction + "\n문의: " + QUESTION
print("모델에 보낼 입력:", prompt)
