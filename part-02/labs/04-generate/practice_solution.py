# 확인 답안: 먼저 직접 시도한 뒤 코드를 읽어 비교합니다.
# 이 답안은 True로 바꾼 예입니다. 실행하면 실제 모델을 준비하므로 먼저 코드를 읽어 비교하세요.
from beginner_model import ask_once  # 모델 준비와 생성은 이 함수 안에서 처리합니다.
QUESTION = "비밀번호를 잊었어요."
USE_REAL_MODEL = True  # False는 고정 예시, True는 Qwen 실제 실행입니다.
answer = ask_once(QUESTION, live=USE_REAL_MODEL)
print("실제 실행 여부:", USE_REAL_MODEL)
print("문의:", QUESTION)
print("분류 초안:", answer)
