# 준비 파일: 토크나이저·모델·파일 처리를 짧은 함수로 제공합니다.
import model_tools as tools

# 한 Python 프로그램 안에서만 재사용합니다. 다른 파일 실행으로 넘어가면 새로 로딩합니다.
_tokenizer = None
_model = None

def prepare_tokenizer():
    global _tokenizer
    if _tokenizer is None:
        _tokenizer = tools.load_tokenizer()
    return tools.MODEL_ID

def inspect_tokens(text):
    tools.make_prompt(text)  # 빈 문의를 다운로드 전에 확인합니다.
    prepare_tokenizer()
    ids = _tokenizer.encode(text, add_special_tokens=False)
    return {"ids": ids, "pieces": _tokenizer.convert_ids_to_tokens(ids),
            "count": len(ids), "restored": _tokenizer.decode(ids)}

def ask_once(question, live=False):
    global _model
    tools.make_prompt(question)
    if type(live) is not bool:
        raise SystemExit("USE_REAL_MODEL은 True 또는 False로 적으세요.")
    if not live:
        return "보류"  # 실제 분류가 아닌 고정 예시입니다.
    prepare_tokenizer()
    if _model is None:
        _model = tools.load_model()
    return tools.generate_label(_tokenizer, _model, question)

def read_cases(data_file):
    return tools.read_test_rows(tools.ROOT / data_file)

def run_cases(data_file, count=1, live=False):
    if type(count) is not int or count < 1:
        raise SystemExit("RUN_COUNT는 1 이상의 정수로 적으세요.")
    rows = read_cases(data_file)
    results = []
    for row in rows[:count]:
        # 정답 category는 생성 입력에 넣지 않고 결과 비교용으로만 보관합니다.
        answer = ask_once(row["message"], live)
        results.append({"id": row["id"], "message": row["message"], "expected": row["category"],
                        "answer": answer, "mode": "live" if live else "demo"})
    return results

def save_examples(data_file, count=1, live=False):
    if type(live) is not bool:
        raise SystemExit("USE_REAL_MODEL은 True 또는 False로 적으세요.")
    # 엔진이 모델을 한 번 읽고 선택한 문의를 순서대로 실행·저장합니다.
    return tools.run_baseline(tools.ROOT / data_file, live=live, limit=count)
