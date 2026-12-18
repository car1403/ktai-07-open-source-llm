input_ids = [10, 20, 30]
# 오늘 바꿀 곳: 모델이 새로 생성했다고 가정한 숫자입니다.
NEW_TOKEN = 60
# 리스트의 +는 두 목록을 이어 붙입니다. 숫자별 덧셈이 아닙니다.
full_output = input_ids + [NEW_TOKEN, 50]
input_length = len(input_ids)
new_tokens = full_output[input_length:]  # 입력 길이만큼 앞부분을 제외합니다.
print("전체:", full_output)
print("새 토큰:", new_tokens)
