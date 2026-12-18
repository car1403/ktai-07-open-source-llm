# 기준 결과를 저장하고 다시 읽기

[← 파트 목차](../../README.md) · [배우는 내용](../../lesson.md)

## 먼저 이해하기

baseline-live와 baseline-demo를 별도 파일로 저장합니다. 저장이 완료되면 같은 이름의 파일을 교체하며, 저장 실패 시 이전 완성 결과는 유지합니다.

![실습 흐름](../../../assets/images/baseline-flow.svg)

## 실행하고 읽기

[main.py](main.py)의 입력값과 한글 주석을 읽고 ▶ Run Python File in Terminal로 실행합니다. 실제 실행 옵션은 터미널을 사용합니다. 07 최상위의 활성화된 환경에서 Windows는 py, macOS는 python을 사용합니다.

```powershell
py part-03/labs/04-save-baseline/main.py
```

기본 출력:

```text
S-1 demo 요금 요금
S-2 demo 배송 요금
S-3 demo 계정 요금
저장: outputs/baseline-demo.jsonl
고정 데모입니다. 이 결과로 모델 성능을 계산하지 않습니다.
다시 읽은 결과:
S-1 demo 요금 요금
```

## 코드 처리 순서

1. 데모·실제 모드를 선택하고 run_baseline을 호출합니다.
2. 전체 문의의 결과를 모드별 파일에 저장합니다.
3. JSONL을 다시 읽고 표시할 결과 수만큼 출력합니다.

## 개수를 잘못 바꿨다면

SHOW_COUNT는 1 이상의 정수로 적습니다. 0·음수·문자열이면 한국어 안내로 종료합니다. 원본 문의 수보다 크게 적으면 있는 만큼만 읽습니다. 잘못된 개수는 파일 처리·실제 모델 로딩 전에 확인합니다.

## 직접 바꾸기

저장한 결과 세 건을 다시 읽습니다. 06 test가 세 건보다 작으면 있는 만큼만 표시됩니다.

바꾸기 전:

```python
SHOW_COUNT = 1
```

바꾼 모습:

```python
SHOW_COUNT = 3
```

같은 이름의 값을 아래에 새로 추가하지 말고 원래 줄을 교체합니다. 저장 후 다시 실행해 입력·함수·출력 중 어느 부분이 달라졌는지 읽습니다.

<details>
<summary>풀이와 수정 후 결과</summary>

[solution.py](solution.py)는 위 요구사항의 풀이입니다. 먼저 직접 바꾼 뒤 비교합니다. 준비 함수 전체를 새로 구현할 필요는 없습니다.

```text
S-1 demo 요금 요금
S-2 demo 배송 요금
S-3 demo 계정 요금
저장: outputs/baseline-demo.jsonl
고정 데모입니다. 이 결과로 모델 성능을 계산하지 않습니다.
다시 읽은 결과:
S-1 demo 요금 요금
S-2 demo 배송 요금
S-3 demo 계정 요금
```

실제 모델 연결 시 출력은 고정 예시와 다를 수 있습니다. 다운로드 없는 랩은 같은 입력에서 위 결과를 확인합니다.

</details>

## 실제 Qwen으로 연결

[환경 준비](../../../SETUP.md)를 마친 뒤 07 최상위 터미널에서 실행합니다. --live는 Qwen 경로입니다. 처음에는 다운로드·로딩 시간이 걸립니다.

```powershell
py part-03/labs/04-save-baseline/main.py --live
```

실제 분류 응답은 위 고정 데모 출력으로 미리 단정하지 않습니다. 실패하면 안내에 따라 환경·다운로드·메모리를 확인하고 데모 결과와 구분합니다.

## 06 파일을 사용한다면

06 outputs/my-app/test.jsonl을 07 data/from-06/test.jsonl로 복사한 뒤 main.py의 DATA_FILE을 "data/from-06/test.jsonl"로 바꿉니다. 폴더만 만들고 파일 복사를 빼먹지 않습니다. 기본 예상 출력은 제공 샘플 기준이라 문의 ID·건수가 달라질 수 있습니다. 08에도 같은 test를 사용합니다.

[← 이전 랩](../03-count-matches/README.md) · [직접 코딩·워크숍·과제](../../README.md)

## 저장 다음에 집계하기

실제 실행이 완료되어 outputs/baseline-live.jsonl이 생긴 뒤 아래 명령을 실행합니다. 이 명령 자체는 모델을 부르지 않습니다.

```powershell
py score_baseline.py --results outputs/baseline-live.jsonl
```

데모 파일을 확인하려면 --results의 파일 이름을 baseline-demo.jsonl로 바꿉니다. 이때는 모델 성능을 계산하지 않는다는 안내만 나옵니다. 폴더나 파일이 없으면 저장 완료 출력을 먼저 확인합니다. 잘못된 해시·중복 ID·섞인 실행 조건은 기록 오류이므로 원본 결과를 확인하고, 점수를 얻기 위해 값을 임의로 고치지 않습니다.
