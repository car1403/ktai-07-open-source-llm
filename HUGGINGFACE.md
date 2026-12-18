# Hugging Face 첫 사용 · 페이지에서 무엇을 찾나요?

[전체 목차](README.md) · [설치와 문제 해결](SETUP.md)

## 1. 사이트와 실행 프로그램은 다릅니다

Hugging Face Hub는 다른 사람이 공개한 모델·설명·파일을 찾는 곳입니다. 웹 페이지를 열었다고 내 PC에서 모델이 실행되는 것은 아닙니다. 이번 수업은 페이지에서 파일을 확인한 뒤 Python으로 내려받아 실행합니다.

| 이름 | 쉬운 역할 |
|---|---|
| Hugging Face Hub | 모델과 설명·파일을 찾는 곳 |
| Transformers | 모델·토크나이저를 불러오는 Python 도구 |
| PyTorch | 모델의 숫자 계산을 실행하는 도구 |
| 토크나이저 | 문장을 모델이 사용할 토큰 ID로 바꾸는 기능 |
| 모델 가중치 | 모델이 학습해 둔 숫자 값 |

![Ollama에서 직접 실행으로 이어가기](assets/images/beginner-model-path.svg)

01의 Ollama를 지우거나 바꾸는 활동이 아닙니다. 기존 컨테이너는 선택 비교에서 재사용하고, 07은 08의 학습을 준비하기 위해 Transformers용 파일을 따로 사용합니다.

## 2. 브라우저에서 수업 모델 찾기

1. [Models 목록](https://huggingface.co/models)을 엽니다.
2. 검색 칸에 Qwen2.5-0.5B-Instruct를 넣습니다.
3. 게시자가 Qwen인 [수업 모델 페이지](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)를 엽니다.
4. 위쪽 이름에서 게시자 Qwen과 모델 이름 Qwen2.5-0.5B-Instruct를 확인합니다. 코드에 넣는 전체 ID는 `Qwen/Qwen2.5-0.5B-Instruct`입니다.
5. Model card에서 목적·설명·License를 읽습니다. Files 또는 Files and versions에서 파일 목록을 봅니다. 화면 메뉴의 위치가 조금 달라도 같은 이름을 찾습니다.

여기서 해야 할 일은 페이지 전체를 외우는 것이 아니라 모델 ID와 사용 조건을 확인하는 것입니다. 코드 예제를 전부 복사해 교안 파일을 덮어쓰지 않습니다.

## 3. 카드에 있는 말을 읽어 봅니다

| 보이는 말 | 지금 이해할 내용 |
|---|---|
| Text Generation | 텍스트를 생성하는 모델 |
| Instruct | 지시에 응답하도록 조정된 모델 이름의 일부 |
| 0.5B | 모델 규모를 나타내는 이름. PC 메모리가 0.5GB면 된다는 뜻이 아님 |
| License | 사용 조건을 확인할 표시 |
| Use this model | 여러 실행 방법을 안내하는 메뉴 |

수업 모델의 공식 카드에는 Apache-2.0이 표시되어 있습니다. 다른 모델의 조건까지 같은 것으로 판단하지 않습니다. 작은 모델을 고른 목적은 실행 흐름을 배우기 위한 것이며 한국어 분류 성능을 보장하지 않습니다. [공식 모델 카드](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)

## 4. Files에서 보는 것

| 파일 예 | 하는 일 |
|---|---|
| config.json | 모델 설정 |
| tokenizer.json·tokenizer_config.json | 토큰 변환과 채팅 입력 설정 |
| model.safetensors | 모델 가중치 |

[파일 목록](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/main)은 역할을 관찰하기 위한 것입니다. 파일을 하나씩 직접 받지 않고 준비된 Python 함수가 필요한 파일을 받도록 합니다. [공식 다운로드 설명](https://huggingface.co/docs/huggingface_hub/guides/download)

## 5. 계정·비용을 구분합니다

이번 기본 경로는 공개 수업 모델을 내려받아 내 PC에서 실행합니다. Hugging Face의 유료 GPU 서버나 추론 API를 신청하는 절차는 포함하지 않습니다. 기본에서 계정·접근 토큰 발급을 일괄 과제로 요구하지 않습니다. 모델에 로그인·접근 승인이 표시되면 현재 모델의 조건을 선생님과 확인합니다. 토큰을 코드·질문 게시글에 적지 않습니다.

파일 다운로드와 내 PC 계산에는 인터넷·디스크·메모리·전력을 사용합니다. Hugging Face의 호스팅 추론·GPU 서비스와 선택 OpenAI·Gemini 비교는 별도 이용 방식입니다. [공식 서비스 요금 안내](https://huggingface.co/pricing)

## 6. 세 단계를 나누어 확인합니다

| 단계 | 준비된 파일 | 완료 때 확인할 것 |
|---|---|---|
| 라이브러리 설치 | SETUP의 requirements.txt | pip check 성공 |
| 토크나이저 준비 | `python -m lessons.show_tokens` | 문장의 토큰 조각과 숫자 ID |
| 실제 생성 | `python -m lessons.classify_one` | 모델에 전달된 프롬프트와 실제 응답 |

가중치는 실제 생성 때 추가로 받을 수 있습니다. 캐시 파일을 받았더라도 Python을 새로 실행하면 메모리로 읽는 시간이 필요합니다. 토크나이저 성공만으로 모델 생성까지 성공했다고 적지 않습니다.

## 7. 내 PC가 느리거나 실행이 막혔다면

다운로드 중이면 같은 명령을 여러 번 켜지 않습니다. 멈추려면 해당 터미널에서 Ctrl+C를 누릅니다. 인터넷·디스크·오류 마지막 문장을 확인합니다. 메모리 부족이면 다른 모델을 종료하고 한 건부터 확인합니다. 캐시 삭제나 라이브러리 전체 재설치를 첫 해결 방법으로 삼지 않습니다.

다운로드 캐시는 보통 사용자 홈의 .cache/huggingface/hub에 있지만 설정으로 달라질 수 있습니다. .venv와 캐시는 서로 다릅니다. [공식 캐시 안내](https://huggingface.co/docs/huggingface_hub/guides/manage-cache)

실제 실행이 막히면 고정 예시·카드 읽기·파일 관찰로 이어갈 수 있습니다. 실제 모델 성공과 구분하고 미완료 실행은 별도로 보완합니다. [상황별 해결](SETUP.md)
