# 선택 활동: 같은 문의를 앞 교과의 API·Ollama에 보냅니다. Qwen 실행과 구분합니다.
from model_tools import make_prompt
from providers import generate, select_provider
QUESTION = "상품을 아직 받지 못했어요."
provider = select_provider()  # --openai / --gemini / --ollama qwen|kt, 생략하면 demo
prompt = make_prompt(QUESTION)  # 먼저 보낼 문자열을 따로 만듭니다.
# 준비 함수는 실행 방식·모델 ID·답변이라는 세 값을 반환합니다.
mode, model, answer = generate(provider, prompt, "배송")
print("모드:", mode)
print("모델:", model)
print("초안:", answer)
print("같은 문의 한 건의 비교입니다. 전체 성능이나 학습 효과가 아닙니다.")
