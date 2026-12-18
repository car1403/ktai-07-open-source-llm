# 확인 답안: 먼저 직접 시도한 뒤 코드를 읽어 비교합니다.
# 모델 생성 답안은 False로 남겼습니다. 실제 확인 시 학생이 True로 바꿉니다.
from beginner_model import inspect_tokens  # 실제 모델 토크나이저를 쓰는 준비 함수입니다.
QUESTION = "12345"
result = inspect_tokens(QUESTION)
print("문자 수:", len(QUESTION))
print("토큰 조각:", result["pieces"])
print("토큰 ID:", result["ids"])
print("토큰 수:", result["count"])
print("복원한 문장:", result["restored"])
