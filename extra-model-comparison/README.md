# 선택 비교 · 앞 교과의 API·Ollama 재사용

> Part 03의 선택 챌린지입니다. 07 기본은 Qwen 직접 실행이며 외부 API 비교는 필수가 아닙니다.

[← 전체 목차](../README.md) · [Part 03](../part-03/README.md)

Qwen 기준 결과를 먼저 확인한 뒤 준비된 다른 제공사 하나로 같은 문의를 비교합니다. 새로운 필수 설치 단계가 아닙니다. 07 기본 .venv와 최상위 .env를 그대로 사용합니다. 이 폴더에는 별도 환경을 만들지 않습니다.

main.py의 QUESTION을 확인하고 07 최상위의 활성화된 터미널에서 아래 중 하나를 실행합니다. 옵션을 빼면 고정 데모입니다.

```powershell
py extra-model-comparison/main.py
py extra-model-comparison/main.py --openai
py extra-model-comparison/main.py --gemini
py extra-model-comparison/main.py --ollama qwen
py extra-model-comparison/main.py --ollama kt
```

--live는 여기서 사용하지 않습니다. 07의 기존 Qwen 명령 옵션 --live와 외부 API를 구분하기 위해 OpenAI는 --openai입니다. 실제 API 사용은 각 계정의 요금·한도를 확인합니다. 키는 최상위 .env에만 둡니다.

Ollama는 Docker Desktop의 Containers에서 기존 ktai-ollama를 Start합니다. Exec의 ollama list로 이미 받은 모델을 확인합니다. PC 터미널에서는 아래와 같습니다.

```powershell
docker start ktai-ollama
docker exec ktai-ollama ollama list
```

Docker를 이번에 다시 설치하거나 모든 모델을 새로 받는 것은 필수 활동이 아닙니다. 호스트 포트가 다르면 .env의 OLLAMA_PORT를 맞춥니다. 실행 후 문의·제공사·실제 응답을 기록하고 분류만 나왔는지, 내용이 맞는지 확인합니다. 저장된 다른 데이터셋의 정확도와 한 건을 직접 비교하지 않습니다.

**직접 수정:** QUESTION을 같은 계정 문의로 바꾸어 Qwen과 선택 제공사를 각각 실행합니다. 예: “로그인 비밀번호를 잊어버렸어요.” 결과가 다르면 지시·문의·출력 조건을 먼저 대조합니다.
