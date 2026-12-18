# 같은 폴더 준비 파일에서 문자열을 만드는 함수만 가져옵니다.
from model_tools import make_prompt
# 오늘 바꿀 곳: 문의입니다. 정답 category를 덧붙이지 않습니다.
QUESTION = "상품을 아직 받지 못했어요."
prompt = make_prompt(QUESTION)
print(prompt)
