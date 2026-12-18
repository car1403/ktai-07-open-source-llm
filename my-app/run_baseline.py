import sys
from pathlib import Path

# 과정 최상위에 있는 모델 준비 함수를 가져옵니다.
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from model_tools import read_test_rows, run_baseline


if __name__ == "__main__":
    data_file = ROOT / "data/from-06/test.jsonl"
    output_dir = ROOT / "outputs/my-app"
    preview = True  # 한 건을 확인한 다음 False로 바꾸면 파일 전체를 실행합니다.

    # 정답은 결과를 비교할 때 사용합니다. 모델에는 문의와 분류 지시를 보냅니다.
    cases = read_test_rows(data_file)
    print("원본 문의 수:", len(cases))
    print("첫 문의:", cases[0]["message"])
    limit = 1 if preview else None
    run_baseline(data_file, live=True, limit=limit, preview=preview, output_dir=output_dir)
