# 기본 실습: Qwen으로 문의 한 건 분류하기
from beginner_model import ask_once  # 모델 준비와 생성은 이 함수 안에서 처리합니다.
QUESTION = "비밀번호를 잊었어요."
USE_REAL_MODEL = False  # False는 고정 예시, True는 Qwen 실제 실행입니다.
answer = ask_once(QUESTION, live=USE_REAL_MODEL)
print("실제 실행 여부:", USE_REAL_MODEL)
print("문의:", QUESTION)
print("분류 초안:", answer)
