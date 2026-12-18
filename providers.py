# 준비 파일: 학생은 먼저 main.py의 질문·기준·표시 옵션을 수정합니다.
# 이 파일의 검증·통신·파일 처리 코드는 필요할 때 선생님과 읽습니다.
# argparse는 실행 옵션, json은 요청 형식, os는 .env에서 읽은 설정에 사용합니다.
import argparse
import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


# 준비 코드: .env에서 키·모델 설정을 읽습니다. 학생은 이 통신 파일을 직접 실행하지 않습니다.
from pathlib import Path
try:
    from dotenv import load_dotenv
except ImportError:
    pass
else:
    for parent in Path(__file__).resolve().parents:
        if (parent / "baseline.py").is_file() and (parent / "data").is_dir():
            load_dotenv(parent / ".env", override=True, encoding="utf-8-sig")
            break


LOCAL_MODELS = {
    "qwen": "qwen2.5:0.5b",
    "kt": "hf.co/mykor/Midm-2.0-Mini-Instruct-gguf:Q4_K_M",
}


def select_provider():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--gemini", action="store_true", help="Gemini API 호출")
    group.add_argument("--openai", action="store_true", help="OpenAI API 호출")
    group.add_argument("--ollama", choices=LOCAL_MODELS, help="01에서 준비한 로컬 모델 호출")
    args = parser.parse_args()
    if args.ollama:
        return args.ollama
    if args.gemini:
        return "gemini"
    if args.openai:
        return "openai"
    return "demo"


def get_model_id(provider):
    # 연결이 실패해도 어떤 모델을 요청했는지 결과에 남깁니다.
    if provider == "demo":
        return None
    if provider in ("openai", "gemini"):
        return os.environ.get("OPENAI_MODEL" if provider == "openai" else "GEMINI_MODEL", "").strip() or None
    if provider in LOCAL_MODELS:
        return LOCAL_MODELS[provider]
    raise SystemExit("제공사는 demo, openai, gemini, qwen, kt 중 하나여야 합니다.")


def generate(provider, prompt, example):
    """(실행 방식, 모델 ID, 답변)을 반환합니다. example은 데모 고정 출력입니다."""
    get_model_id(provider)
    if not isinstance(prompt, str) or not prompt.strip():
        raise SystemExit("모델에 보낼 입력이 비어 있습니다. 질문과 답변 지시를 확인하세요.")
    if provider == "demo":
        return "demo", None, example
    if provider == "openai":
        model = os.environ.get("OPENAI_MODEL", "").strip()
        if not model or not os.environ.get("OPENAI_API_KEY", "").strip():
            raise SystemExit("최상위 .env에 OPENAI_MODEL과 OPENAI_API_KEY를 입력하고 저장하세요. SETUP.md를 참고하세요.")
        try:
            from openai import APIConnectionError, APIStatusError, OpenAI
        except ImportError:
            raise SystemExit("가상환경에 requirements.txt를 설치하세요.") from None
        try:
            response = OpenAI(timeout=45, max_retries=0).responses.create(
                model=model, input=prompt, store=False, max_output_tokens=512
            )
        except APIStatusError as error:
            if error.status_code == 404:
                raise SystemExit("OpenAI 요청 실패 (HTTP 404). .env의 모델 ID·사용 권한·종료 일정과 API 주소를 확인하세요. 교과 최상위 API-MODELS.md를 참고하세요.") from None
            raise SystemExit(f"OpenAI 요청 실패 (HTTP {error.status_code})") from None
        except APIConnectionError:
            raise SystemExit("OpenAI API에 연결하지 못했습니다.") from None
        answer = response.output_text
        mode = "api"
    elif provider == "gemini":
        model = os.environ.get("GEMINI_MODEL", "").strip()
        key = os.environ.get("GEMINI_API_KEY", "").strip()
        if not model or not key:
            raise SystemExit("최상위 .env에 GEMINI_MODEL과 GEMINI_API_KEY를 입력하고 저장하세요.")
        try:
            from google import genai
            from google.genai import errors, types
        except ImportError:
            raise SystemExit("07 가상환경에 requirements.txt를 설치하세요.") from None
        try:
            with genai.Client(api_key=key, http_options=types.HttpOptions(timeout=30000)) as client:
                response = client.models.generate_content(model=model, contents=prompt,
                    config=types.GenerateContentConfig(max_output_tokens=512))
                answer = response.text
        except errors.APIError as error:
            raise SystemExit(f"Gemini 요청 실패 (HTTP {error.code}). 무료 한도와 모델 설정을 확인하세요.") from None
        except Exception:
            raise SystemExit("Gemini 연결에 실패했습니다. 인터넷과 SDK 설치를 확인하세요.") from None
        mode = "gemini"
    else:
        model = LOCAL_MODELS[provider]
        port = os.environ.get("OLLAMA_PORT", "11434")
        if not port.isascii() or not port.isdecimal() or len(port) > 5 or not 1 <= int(port) <= 65535:
            raise SystemExit("OLLAMA_PORT에는 1~65535 사이의 포트 번호를 넣으세요.")
        payload = {"model": model, "prompt": prompt, "stream": False, "options": {"num_predict": 256}}
        request = Request(
            f"http://127.0.0.1:{port}/api/generate",
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urlopen(request, timeout=180) as response:
                answer = json.load(response)["response"]
        except HTTPError as error:
            raise SystemExit(f"Ollama 요청 실패 (HTTP {error.code}). 모델 태그와 컨테이너 상태를 확인하세요.") from None
        except (URLError, TimeoutError, OSError):
            raise SystemExit("Ollama에 연결하지 못했습니다. Docker 실행 상태와 포트를 확인하세요.") from None
        except (ValueError, KeyError, TypeError):
            raise SystemExit("Ollama 응답에서 답변을 읽지 못했습니다.") from None
        mode = "ollama"
    if not isinstance(answer, str) or not answer.strip():
        raise SystemExit("모델이 텍스트 답변을 반환하지 않았습니다.")
    return mode, model, answer
