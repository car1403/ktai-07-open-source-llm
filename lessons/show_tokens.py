from beginner_model import inspect_tokens
from model_tools import MODEL_ID


if __name__ == "__main__":
    # 문장을 바꾸고 같은 토크나이저에서 조각과 ID가 어떻게 달라지는지 봅니다.
    message = "배송 주소를 바꾸고 싶어요."
    print("모델 카드:", "https://huggingface.co/" + MODEL_ID)
    print("입력:", message)
    result = inspect_tokens(message)
    print("조각:", result["pieces"])
    print("숫자 ID:", result["ids"])
    print("개수:", result["count"], "복원:", result["restored"])
