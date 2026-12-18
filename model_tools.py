# 준비 파일: 학생은 먼저 main.py의 문의와 출력 결과를 읽습니다.
# Path는 파일 위치, json은 JSONL 읽기·쓰기, hashlib는 같은 데이터 파일인지 기록하는 기능입니다.
from pathlib import Path
import argparse
import hashlib
import json
import tempfile  # 저장이 끝난 파일만 최종 결과로 교체하기 위한 준비 기능입니다.

MODEL_ID = "Qwen/Qwen2.5-0.5B-Instruct"
LABELS = ("요금", "배송", "계정")
MAX_NEW_TOKENS = 12  # 08 기본 생성 예제와 같은 출력 상한을 유지합니다.
ROOT = None
for parent in Path(__file__).resolve().parents:
    if (parent / "baseline.py").is_file() and (parent / "data").is_dir():
        ROOT = parent
        break
if ROOT is None:
    raise SystemExit("07 전체 폴더를 열어 주세요. 랩 파일만 복사하면 자료를 찾을 수 없습니다.")


def make_prompt(question):
    """06의 정답을 포함하지 않고 문의와 분류 지시만 만듭니다."""
    if not isinstance(question, str) or question.strip() == "":
        raise SystemExit("모델에 보낼 문의가 비어 있습니다.")
    # 08과 같은 분류 지시를 사용합니다. 함수의 변수 이름은 실행 결과에 영향을 주지 않습니다.
    return f"다음 고객 문의를 요금, 배송, 계정 중 하나로 분류하세요. 분류 이름만 출력하세요.\n문의: {question}"


def use_live_model():
    """--live는 이 교과의 Qwen 직접 실행을 뜻합니다. 옵션이 없으면 데모입니다."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true", help="Qwen 실제 실행 또는 토크나이저 다운로드")
    args = parser.parse_args()
    return args.live


def load_tokenizer():
    """첫 실행은 다운로드할 수 있고, 이후에는 사용자 캐시를 재사용합니다."""
    try:
        from transformers import AutoTokenizer
    except (ImportError, OSError, RuntimeError):
        raise SystemExit("모델 라이브러리를 불러오지 못했습니다. 07 가상환경의 requirements 설치와 SETUP.md를 확인하세요. Windows DLL 오류도 설치 환경을 확인합니다.") from None
    try:
        print("토크나이저 준비 중: 처음에는 다운로드할 수 있습니다.")
        return AutoTokenizer.from_pretrained(MODEL_ID)
    except Exception:
        raise SystemExit("토크나이저를 읽지 못했습니다. 모델 ID·접속·캐시 권한을 확인하세요. HUGGINGFACE.md 참고.") from None


def load_model():
    """CPU 기본 실행용 모델입니다. GPU·양자화 설정은 필수 진도에서 다루지 않습니다."""
    try:
        from transformers import AutoModelForCausalLM
    except (ImportError, OSError, RuntimeError):
        raise SystemExit("모델 라이브러리를 불러오지 못했습니다. 07 가상환경의 requirements 설치와 SETUP.md를 확인하세요. Windows DLL 오류도 설치 환경을 확인합니다.") from None
    try:
        print("모델 준비 중: 다운로드·메모리 로딩이 끝날 때까지 기다려 주세요.")
        model = AutoModelForCausalLM.from_pretrained(MODEL_ID, use_safetensors=True)
        return model.eval()  # 학습이 아닌 추론에 맞는 상태로 바꿉니다.
    except Exception:
        raise SystemExit("모델을 읽지 못했습니다. 인터넷·디스크·메모리를 확인하세요. 가중치 다운로드는 시간이 걸립니다.") from None


def generate_label(tokenizer, model, question):
    """문의 한 건을 실제 모델로 분류합니다. 입력 부분을 제외한 새 답변만 반환합니다."""
    prompt = make_prompt(question)
    try:
        import torch
        messages = [{"role": "user", "content": prompt}]
        # 채팅 템플릿은 역할과 답변 시작 위치를 모델이 배운 형식으로 표시합니다.
        inputs = tokenizer.apply_chat_template(messages, tokenize=True,
            add_generation_prompt=True, return_dict=True, return_tensors="pt")
        inputs = inputs.to(model.device)  # 모델과 입력을 같은 계산 장치에 둡니다.
        with torch.inference_mode():  # 학습용 계산 기록은 만들지 않습니다.
            output = model.generate(**inputs, max_new_tokens=MAX_NEW_TOKENS, do_sample=False)
        input_length = inputs["input_ids"].shape[1]
        new_tokens = output[0, input_length:]  # 앞의 입력을 빼고 새로 만든 토큰만 남깁니다.
        answer = tokenizer.decode(new_tokens, skip_special_tokens=True).strip()
    except Exception:
        raise SystemExit("모델 생성에 실패했습니다. 메모리·설치 환경을 확인하고 짧은 문의 한 건부터 실행하세요.") from None
    if answer == "":
        raise SystemExit("모델이 빈 답변을 반환했습니다. 입력과 생성 설정을 확인하세요.")
    return answer


def read_test_rows(path):
    """학생용 함수: 검사한 문의 목록만 돌려줍니다."""
    rows, data_hash = _read_test_file(path)
    return rows


def _read_test_file(path):
    """준비 함수: 같은 파일 내용으로 검사한 문의와 해시를 함께 반환합니다."""
    try:
        # 원본과 해시 기록이 같은 파일 내용을 가리키도록 한 번 읽습니다.
        raw_bytes = path.read_bytes()
        text = raw_bytes.decode("utf-8-sig")
    except (OSError, UnicodeError):
        raise SystemExit("평가 파일을 읽지 못했습니다. --data 위치와 UTF-8 저장을 확인하세요.") from None
    rows = []
    seen_ids = set()
    for line_number, line in enumerate(text.splitlines(), 1):
        if line.strip() == "":
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            raise SystemExit(f"{line_number}번 줄의 JSON 문법을 확인하세요.") from None
        if not isinstance(row, dict):
            raise SystemExit(f"{line_number}번 줄은 JSON 객체여야 합니다.")
        for key in ("id", "message", "category"):
            if not isinstance(row.get(key), str) or row[key].strip() == "":
                raise SystemExit(f"{line_number}번 줄의 {key} 값을 확인하세요.")
        if row["category"] not in LABELS:
            raise SystemExit(f"{line_number}번 줄의 category는 요금·배송·계정 중 하나여야 합니다.")
        row_id = row["id"].strip()
        if row_id in seen_ids:
            raise SystemExit(f"{line_number}번 줄에 같은 문의 ID가 반복됩니다.")
        seen_ids.add(row_id)
        rows.append(row)
    if not rows:
        raise SystemExit("평가 데이터가 비어 있습니다.")
    data_hash = hashlib.sha256(raw_bytes).hexdigest()
    return rows, data_hash


def run_baseline(data_path, live=False, limit=None, *, output_dir=None, preview=False):
    """검사한 문의를 순서대로 실행하고 결과 JSONL을 저장합니다. 정답은 입력에 넣지 않습니다."""
    # 원본 파일의 해시를 유지하고 실행할 앞부분만 고릅니다. 기본 None은 전체 실행입니다.
    if limit is not None and (type(limit) is not int or limit < 1):
        raise SystemExit("실행 개수는 1 이상의 정수로 적으세요.")
    rows, data_hash = _read_test_file(data_path)
    source_count = len(rows)
    if limit is not None:
        rows = rows[:limit]
    if live:
        tokenizer = load_tokenizer()
        model = load_model()  # 문의마다 다시 읽지 않고 한 번만 불러옵니다.
        mode = "live"
        model_id = MODEL_ID
        filename = "baseline-live.jsonl"
    else:
        mode = "demo"
        model_id = None
        filename = "baseline-demo.jsonl"
    records = []
    for row in rows:
        prompt = make_prompt(row["message"])
        if live:
            answer = generate_label(tokenizer, model, row["message"])
        else:
            answer = "요금"  # 고정 예시이며 모델의 예측 결과가 아닙니다.
        record = {"id": row["id"], "message": row["message"], "expected": row["category"], "answer": answer,
                  "mode": mode, "model": model_id, "input": prompt,
                  "data_sha256": data_hash, "max_new_tokens": MAX_NEW_TOKENS, "do_sample": False,
                  "source_count": source_count, "run_count": len(rows)}
        records.append(record)
        print(record["id"], record["mode"], record["expected"], record["answer"])
    if preview:
        filename = f"baseline-preview-{mode}.jsonl"
    folder = ROOT / "outputs" if output_dir is None else Path(output_dir)
    path = folder / filename
    # 준비 코드: 임시 파일 저장이 모두 끝난 뒤 최종 이름으로 교체합니다.
    # 저장 도중 문제가 나도 이전에 완성된 기준 결과는 보존합니다.
    temporary_path = None
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n",
                dir=path.parent, prefix="baseline-", suffix=".tmp", delete=False) as file:
            temporary_path = Path(file.name)
            for record in records:
                file.write(json.dumps(record, ensure_ascii=False) + "\n")
        temporary_path.replace(path)  # Windows에서도 파일을 닫은 뒤 교체합니다.
    except OSError:
        raise SystemExit("기준 결과를 저장하지 못했습니다. 이전 결과는 유지합니다. outputs 위치·저장 공간·권한을 확인하세요.") from None
    finally:
        if temporary_path is not None and temporary_path.exists():
            try:
                temporary_path.unlink()
            except OSError:
                pass  # 남은 .tmp 때문에 원래 저장 오류 안내를 가리지 않습니다.
    print("저장:", path)
    if not live:
        print("고정 데모입니다. 이 결과로 모델 성능을 계산하지 않습니다.")
    return path
