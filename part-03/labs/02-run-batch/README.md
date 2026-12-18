# 한 건에서 두 건으로 늘리기

[파트 목차](../../README.md) · [설치·실행 문제 해결](../../../SETUP.md)

## 무엇을 배우나요?

이번에는 **한 건에서 두 건으로 늘리기**에 집중합니다. 07 전체 폴더와 07 가상환경을 사용합니다. 준비 파일을 하나씩 모두 실행하는 활동이 아닙니다.

## 먼저 실행하기

[practice.py](practice.py)를 열고 ▶ Run Python File in Terminal을 누릅니다. 아래는 그 파일의 코드입니다. 다운로드·로딩 중에는 완료 문구를 기다리고 같은 파일을 여러 번 켜지 않습니다.

```python
from beginner_model import run_cases
DATA_FILE = "data/sample-test.jsonl"
RUN_COUNT = 1
USE_REAL_MODEL = False
results = run_cases(DATA_FILE, RUN_COUNT, live=USE_REAL_MODEL)
for result in results:
    print(result["id"], result["mode"], "초안:", result["answer"], "사람 기준:", result["expected"])
```

## 처음 실행한 결과

```text
S-1 demo 초안: 보류 사람 기준: 요금
```

제공 샘플·기본 설정 기준입니다. 실제 모델 답변과 데이터 변경 후 결과는 달라질 수 있습니다.

## 직접 바꿀 것

RUN_COUNT를 2로 바꿉니다. 준비가 되면 USE_REAL_MODEL을 True로 바꾸어 두 건을 실행합니다. 같은 프로그램 안에서 모델은 재사용합니다.

한 번에 한 값만 바꾸고 저장 → 실행 → 결과 확인을 반복합니다. 토크나이저·모델 실제 실행은 인터넷·디스크·메모리를 사용할 수 있습니다. 설명용 고정 예시와 실제 모델 결과를 구분합니다.

## 결과를 읽는 기준

실제 실행 여부, 문의, 출력 문장을 확인합니다. 토큰 ID와 생성 문장은 실행 조건에 따라 달라질 수 있습니다. 답변이 틀렸다고 설치 실패로 보거나 정답이 나올 때까지 계속 실행하지 않습니다.

<details><summary>시도한 뒤 답안 보기</summary>

[한국어 주석 답안](practice_solution.py)을 먼저 읽습니다. 실제 실행은 학생이 True로 바꾼 경우에 진행합니다. 토크나이저 준비·관찰 파일은 실행하면 실제 토크나이저를 읽습니다. 앞에서 받은 응답을 검토하려고 모델을 다시 부를 필요는 없습니다.

</details>

[기존 상세 예제](reference.md)는 선택 참고이며 --live 방식의 main.py를 모두 실행할 필요는 없습니다.
