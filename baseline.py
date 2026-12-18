# 최상위 실행 파일입니다. 여러 문의를 읽고 결과를 저장하는 준비 함수를 호출합니다.
import argparse
from pathlib import Path
from model_tools import ROOT, run_baseline

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true", help="Qwen 실제 실행. 생략하면 고정 데모")
    parser.add_argument("--data", type=Path, default=ROOT / "data/sample-test.jsonl")
    args = parser.parse_args()
    run_baseline(args.data, args.live)
