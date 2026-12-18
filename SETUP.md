# 07 설치와 첫 실행

[전체 목차](README.md) · [실습 순서](lessons/README.md)

수업 전에 07 폴더를 VS Code로 열고 Python 가상환경을 준비합니다. 기본 실습은 CPU에서 PyTorch와 Transformers를 사용합니다.

## 1. 가상환경과 라이브러리

Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install "torch>=2.6,<3" --index-url https://download.pytorch.org/whl/cpu
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\Activate.ps1
```

macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
```

PowerShell에서 활성화가 막히면 이후 명령의 `python`을 `.\.venv\Scripts\python.exe`로 바꿉니다. macOS 직접 경로는 `.venv/bin/python`입니다.

## 2. 다운로드와 첫 생성

```bash
python -m lessons.show_tokens
python -m lessons.classify_one
```

첫 명령에서 토크나이저를 읽고 숫자 ID를 확인합니다. 두 번째 명령에서 모델 가중치를 받거나 캐시에서 읽고, 메모리에 불러온 뒤 결과를 생성합니다. 다음 수업에도 다운로드한 파일을 재사용할 수 있습니다. 새 프로그램은 실행할 때 모델을 다시 메모리에 불러옵니다.

| 마지막으로 확인한 단계 | 다음에 볼 것 |
|---|---|
| 라이브러리 설치에서 멈춤 | 가상환경 경로, 설치 마지막 오류, `pip check` |
| 토크나이저를 못 읽음 | 모델 ID, 접속, 캐시 경로 |
| Windows 캐시의 symlinks 경고 | 토큰이나 답변이 계속 출력되는지 확인. 캐시는 파일 복사 방식으로 동작할 수 있습니다. |
| 토큰은 표시되고 모델을 못 읽음 | 가중치 다운로드, 디스크 공간, 메모리 로딩 |
| 모델은 읽었고 응답에서 멈춤 | 문의 한 건으로 재실행하고 오류 마지막 줄 확인 |

## 3. 06 데이터 복사

06의 `outputs/my-app/test.jsonl`을 07의 `data/from-06/test.jsonl`로 복사합니다. 없다면 07의 `data/sample-test.jsonl`을 `--data data/sample-test.jsonl`로 지정해 파일 형식을 연습할 수 있습니다. 08로 넘길 기록은 06 데이터로 실행합니다. [06 전달 안내](../ktai-06-llm-data-prep/HANDOFF.md) · [설치 상세 참고](SETUP-details.md)
