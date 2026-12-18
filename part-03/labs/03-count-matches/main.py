# 오늘 바꿀 곳: 뜻은 맞지만 설명이 붙은 답변을 분류 이름만 남겨 봅니다.
ANSWER = "배송입니다."
expected = "배송"
print("사람 정답:", expected)
print("예시 응답:", ANSWER)
matched = ANSWER == expected
print("문자열 정확 일치:", matched)
print("예시 비교이며 모델 성능 수치가 아닙니다.")
