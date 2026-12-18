import argparse
from pathlib import Path

from model_tools import ROOT, run_baseline


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="학습 전 Qwen의 실제 출력과 실행 조건을 저장합니다.")
    parser.add_argument("--data", type=Path, default=ROOT / "data/from-06/test.jsonl")
    parser.add_argument("--preview", action="store_true", help="첫 문의 한 건을 별도 파일에 저장합니다.")
    args = parser.parse_args()

    # 확인용 한 건과 전체 실행은 각각 다른 결과 파일을 사용합니다.
    limit = 1 if args.preview else None
    run_baseline(args.data, live=True, limit=limit, preview=args.preview,
                 output_dir=ROOT / "outputs/lesson-03")
