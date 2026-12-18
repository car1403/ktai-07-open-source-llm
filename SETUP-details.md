# 07 환경 준비 · 먼저 데모, 다음 토크나이저와 모델

> 기존 명령 옵션 방식의 상세 참고입니다. 현재 기본 준비는 SETUP.md를 따릅니다.

[API 모델 사용 안내 · mini 종료 예정일·404 확인](API-MODELS.md)

[← 전체 목차](README.md) · [Hugging Face 첫 사용](HUGGINGFACE.md)

04~06의 기본 Python·VS Code를 재사용합니다. 06에서 사용하던 서버가 있으면 Ctrl+C로 종료하고, File → Open Folder로 07 전체 폴더를 엽니다. 이전 .venv를 복사하지 않습니다. 새 DB·FastAPI 서버는 만들지 않습니다.

## 1. 자료와 폴더

선생님 GitHub의 Code → Download ZIP으로 받아 압축을 풉니다. Windows는 C:\ktai\ktai-07-open-source-llm, macOS는 ~/ktai/ktai-07-open-source-llm에 둡니다. README.md·baseline.py·requirements.txt가 함께 보이는 전체 폴더를 엽니다. 압축 안의 day 폴더만 열지 않습니다.

## 2. 처음 한 번 전체 설치

Terminal → New Terminal을 열고 위치가 07인지 확인합니다. 이전 환경이 켜져 있으면 deactivate합니다. 아래 명령은 한 줄씩 터미널에 입력합니다. Python 파일이나 >>> 대화형 창에 적지 않습니다.

Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py -m pip check
```

macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
```

PyTorch·Transformers와 선택 API 비교용 SDK·dotenv를 처음에 함께 설치합니다. 모델 가중치 다운로드는 이 설치와 별개입니다. 환경 생성은 출력이 거의 없을 수 있고, pip check는 No broken requirements found.를 확인합니다.

```powershell
py -c "import torch, transformers; print('07 라이브러리 준비 완료')"
py baseline.py
```

두 번째 명령은 고정 데모로 샘플 형식과 outputs/baseline-demo.jsonl 생성을 확인합니다. 이 결과의 일치 비율을 실제 모델 성능으로 쓰지 않습니다.

PowerShell 활성화가 막히면 정책을 바꾸지 않고 아래 직접 경로를 사용합니다.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe baseline.py
```

이 방법이면 아래 python 명령도 같은 경로로 바꿉니다. macOS 직접 경로는 .venv/bin/python입니다. 모듈 오류가 있을 때만 python -c "import sys; print(sys.executable)"로 07 .venv 경로를 확인합니다. ▶가 다른 환경을 사용한 경우에만 Python: Select Interpreter에서 07 .venv를 선택합니다.

## 3. 다음날·새 터미널

생성·설치를 반복하지 않습니다. 07 최상위에서 실행합니다.

Windows:

```powershell
.\.venv\Scripts\Activate.ps1
py baseline.py
```

macOS:

```bash
source .venv/bin/activate
python baseline.py
```

## 4. 실제 다운로드와 생성 순서

아래는 Windows 명령입니다. macOS의 활성화된 환경에서는 py 대신 python을 사용합니다. 모두 한꺼번에 붙이지 않고 하나씩 결과를 확인합니다.

```powershell
py part-02/labs/02-tokenizer/main.py --live
py part-02/labs/04-generate/main.py --live
```

첫 명령은 토크나이저를 받고 토큰 ID·복원을 확인합니다. 두 번째는 가중치를 읽고 실제 분류를 생성합니다. 다운로드 도중 출력이 느리다고 즉시 같은 명령을 여러 번 켜지 않습니다. 멈추려면 Ctrl+C를 사용하고 다음 실행에서 다시 확인합니다.

기본 모델은 Qwen/Qwen2.5-0.5B-Instruct입니다. 기본 경로는 CPU이며 CUDA·GPU·MPS 설치를 필수로 요구하지 않습니다. 장비·네트워크·메모리에 따라 시간이 달라집니다. 모델 카드의 용량 숫자만으로 전체 실행 메모리를 판단하지 않습니다. [파일·캐시·오류 안내](HUGGINGFACE.md)를 참고합니다.

## 여기까지 어떤 상태인지 확인합니다

| 확인한 것 | 성공을 확인할 화면 | 아직 확인하지 않은 것 |
|---|---|---|
| 라이브러리 설치 | 07 라이브러리 준비 완료 | 모델 다운로드·실제 생성 |
| baseline.py 기본 실행 | baseline-demo.jsonl 저장 | 실제 모델 성능 |
| 토크나이저 --live | 토큰 ID·복원 출력 | 생성 모델의 실제 답변 |
| 한 건 생성 --live | 실제 응답 출력 | 여러 문의의 정확도·학습 효과 |

토크나이저 실행에서는 ‘토크나이저 준비 중’이 보일 수 있고, 실제 생성에서는 이어 ‘모델 준비 중’이 보입니다. 준비 문구만 보고 성공으로 기록하지 말고 아래 토큰 결과·실제 응답까지 확인합니다. 모델을 이미 다운로드했어도 새 Python 실행에서 메모리로 읽는 시간은 필요합니다.

## 5. 06 test 파일 연결

Explorer에서 07 data 아래 from-06 폴더를 만듭니다. 06 outputs/my-app/test.jsonl을 복사해 다음 위치에 둡니다. 원본은 이동하지 않습니다.

```text
ktai-07-open-source-llm/data/from-06/test.jsonl
```

06 파일이 아직 없으면 제공 data/sample-test.jsonl로 진행할 수 있습니다. 자동으로 샘플로 바꿔 쓰지 않습니다. Part 03 랩 01·02·04의 DATA_FILE을 각각 직접 바꿉니다. 서로 다른 파일의 변수는 자동으로 함께 바뀌지 않습니다.

바꾸기 전:

```python
DATA_FILE = "data/sample-test.jsonl"
```

바꾼 모습:

```python
DATA_FILE = "data/from-06/test.jsonl"
```

변경한 파일을 저장하고 실행합니다. 이 변경은 Python의 변수 줄을 고치는 것으로, 터미널 명령에 DATA_FILE = ...을 입력하는 것이 아닙니다. 또는 최상위에서 명시적으로 실행합니다.

```powershell
py baseline.py --data data/from-06/test.jsonl
py baseline.py --live --data data/from-06/test.jsonl
```

첫 줄은 형식 확인용 데모, 두 번째는 실제 Qwen입니다. 파일이 없거나 JSON·필수 값·ID·분류가 잘못되면 다운로드 전에 안내합니다. 실행 결과의 id·expected가 원본과 같은지 읽습니다.

결과에는 모델·입력 지시·생성 설정·데이터 파일 해시도 기록합니다. 같은 파일을 복사하면 해시가 같습니다. 줄바꿈·내용을 고치면 달라질 수 있습니다. 결과 파일 이름은 같은 모드에서 저장이 완료되면 교체합니다. 저장 중 오류가 나면 이전 완성 결과를 유지합니다. 실패한 실행 뒤 예전 결과 파일이 남아 있을 수 있으므로 마지막 ‘저장:’ 출력과 이번 문의 ID를 확인합니다.

## 6. 선택 외부 모델 비교용 .env

Qwen 직접 실행에는 .env 키가 필요하지 않습니다. 선택 비교를 할 때만 07 최상위 .env.example을 복사해 .env로 이름을 바꿉니다. 사용할 제공사 키만 입력하고 저장합니다. Windows Ctrl+C/Ctrl+V, macOS ⌘C/⌘V로 Explorer에서 복사한 뒤 우클릭 Rename을 사용합니다. .env.txt가 되지 않게 확인합니다.

```dotenv
OPENAI_API_KEY=
OPENAI_MODEL=gpt-4.1-mini
GEMINI_API_KEY=
GEMINI_MODEL=gemini-2.5-flash-lite
OLLAMA_PORT=11434
```

모델 ID는 앞 교과에서 정상 동작한 값을 재사용합니다. 이용 가능 여부·API 비용·무료 한도는 계정에서 확인합니다. [선택 비교](extra-model-comparison/README.md)는 같은 07 환경을 사용하며 추가 환경·SDK 설치를 반복하지 않습니다.

## 7. 저장소에 올릴 파일

소스·교재·빈 .env.example·기본 샘플을 올립니다. .venv·.env·outputs·data/from-06·캐시는 제외합니다. GitHub 브라우저 Upload files에는 .gitignore가 적용되지 않으므로 직접 제외합니다. Hugging Face 캐시는 보통 사용자 폴더에 있으며 수업 저장소에 복사하지 않습니다.

## 자주 막히는 곳

| 증상 | 확인 |
|---|---|
| SDK·torch·transformers 없음 | 설치와 실행이 07의 같은 환경인지 확인 |
| baseline은 되는데 실제 실행 실패 | 데모는 모델을 안 읽음. 라이브러리·다운로드·메모리 단계 확인 |
| 다운로드 오류 | 브라우저 모델 페이지·인터넷·디스크·캐시 권한 확인 |
| 실제 생성이 느림 | 한 건으로 시작. 동시에 여러 모델을 켜지 않고 기다리거나 Ctrl+C |
| FileNotFound 또는 평가 파일 안내 | 06 파일 복사 위치와 --data 경로 확인 |
| 분류 대신 설명 문장 | 프로그램 오류와 구분해 출력 형식·내용을 대조 |

[PyTorch 설치 안내](https://pytorch.org/get-started/locally/) · [Transformers 4.57.1 설치](https://huggingface.co/docs/transformers/v4.57.1/en/installation)

[04~08 환경·실행 옵션·파일 전달 비교](COURSE-CONNECTION.md)

## 06에서 넘어왔을 때 주의할 차이

06의 OpenAI용 --live를 그대로 해석하지 않습니다. 여기의 baseline.py --live는 내 PC의 Qwen 생성입니다. 06에서 쓰던 DB 접속 값과 FastAPI의 주소는 기본 실행에 필요하지 않습니다. [공통 연결 안내](COURSE-CONNECTION.md)의 실행 위치·옵션 표를 먼저 봅니다.
