# 저장된 실제 기준 결과의 정확 일치를 확인하는 선택 실행 파일입니다.
import argparse
import json
from pathlib import Path
from model_tools import LABELS

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--results", type=Path, required=True)
    args = parser.parse_args()
    try:
        text = args.results.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError):
        raise SystemExit("결과 파일을 읽지 못했습니다. baseline.py 실행과 파일 경로를 확인하세요.") from None
    rows = []
    for number, line in enumerate(text.splitlines(), 1):
        if line.strip() == "":
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            raise SystemExit(f"{number}번 결과 줄의 JSON 문법을 확인하세요.") from None
        if not isinstance(row, dict):
            raise SystemExit("결과는 JSON 객체여야 합니다.")
        for key in ("id", "expected", "answer", "mode"):
            if not isinstance(row.get(key), str) or row[key].strip() == "":
                raise SystemExit(f"결과의 {key} 값을 확인하세요.")
        if row["expected"] not in LABELS or row["mode"] not in ("demo", "live"):
            raise SystemExit("기준 결과의 정답 분류와 실행 모드를 확인하세요.")
        rows.append(row)
    if not rows:
        raise SystemExit("결과 파일이 비어 있습니다.")
    for row in rows:
        if row["mode"] != "live":
            print("데모가 포함되어 모델 성능을 계산하지 않습니다.")
            return
    # 서로 다른 실행의 결과를 섞어 하나의 정확도처럼 집계하지 않습니다.
    seen_ids = set()
    conditions = set()
    for row in rows:
        if row["id"] in seen_ids:
            raise SystemExit("결과에 같은 문의 ID가 반복됩니다.")
        seen_ids.add(row["id"])
        if not isinstance(row.get("model"), str) or not row["model"].strip():
            raise SystemExit("실제 결과의 모델 ID가 없습니다.")
        data_hash = row.get("data_sha256")
        token_limit = row.get("max_new_tokens")
        sampling = row.get("do_sample")
        if not isinstance(data_hash, str) or len(data_hash) != 64 or any(c not in "0123456789abcdef" for c in data_hash):
            raise SystemExit("결과의 데이터 파일 해시를 확인하세요.")
        if type(token_limit) is not int or token_limit < 1 or type(sampling) is not bool:
            raise SystemExit("결과의 생성 설정 형식을 확인하세요.")
        condition = (row["model"], data_hash, token_limit, sampling)
        try:
            conditions.add(condition)
        except TypeError:
            raise SystemExit("결과의 실행 조건 형식을 확인하세요.") from None
    if len(conditions) != 1:
        raise SystemExit("모델·데이터·생성 조건이 다른 기록을 섞지 마세요.")
    matched = 0
    for row in rows:
        if row["answer"] == row["expected"]:
            matched = matched + 1
        else:
            print(row["id"], "정답:", row["expected"], "응답:", repr(row["answer"]))
    print("문자열 정확 일치:", matched, "/", len(rows))
    print("형식 차이와 내용 오류는 위 원문을 보고 따로 검토합니다.")

if __name__ == "__main__":
    main()
