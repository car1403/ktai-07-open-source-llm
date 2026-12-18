# 확인 답안: 먼저 직접 시도한 뒤 코드를 읽어 비교합니다.
# 모델 생성 답안은 False로 남겼습니다. 실제 확인 시 학생이 True로 바꿉니다.
QUESTION = "상품이 아직 도착하지 않았어요."
instruction = "요금, 배송, 계정 중 하나만 답하세요."
prompt = instruction + "\n문의: " + QUESTION
print("모델에 보낼 입력:", prompt)
