import argparse

from beginner_model import ask_once
from model_tools import MODEL_ID, make_prompt


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="실제 Qwen으로 문의 한 건을 분류합니다.")
    parser.add_argument("message", nargs="?", default="청구서에 할인이 안 보여요.")
    args = parser.parse_args()

    print("모델:", MODEL_ID)
    print("실제 입력:\n" + make_prompt(args.message))
    print("실제 출력:", ask_once(args.message, live=True))
