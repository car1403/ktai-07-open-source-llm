# 기본 실습: 실제 토큰 조각과 숫자 ID 보기
from beginner_model import inspect_tokens  # 실제 모델 토크나이저를 쓰는 준비 함수입니다.
QUESTION = "안녕하세요"
result = inspect_tokens(QUESTION)
print("문자 수:", len(QUESTION))
print("토큰 조각:", result["pieces"])
print("토큰 ID:", result["ids"])
print("토큰 수:", result["count"])
print("복원한 문장:", result["restored"])
