# 오늘 바꿀 곳: 공식 카드에서 전체 ID를 복사합니다.
MODEL_ID = "Qwen/Qwen2.5-0.5B-Instruct"
if "/" in MODEL_ID:
    publisher, name = MODEL_ID.split("/", 1)  # 첫 슬래시를 기준으로 두 문자열로 나눕니다.
    print("게시자:", publisher)
    print("이름:", name)
else:
    print("게시자를 포함한 전체 모델 ID를 확인하세요.")
