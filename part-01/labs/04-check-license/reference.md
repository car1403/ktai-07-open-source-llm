# 사용 조건을 카드와 대조

[← 파트 목차](../../README.md) · [배우는 내용](../../lesson.md)

## 먼저 이해하기

라이선스 이름은 모델별로 확인합니다. 오픈 모델이라고 모든 사용 조건이 같은 것은 아닙니다.

## 실행하고 읽기

[main.py](main.py)의 입력값과 한글 주석을 읽고 ▶ Run Python File in Terminal로 실행합니다. 실제 실행 옵션은 터미널을 사용합니다. 07 최상위의 활성화된 환경에서 Windows는 py, macOS는 python을 사용합니다.

```powershell
py part-01/labs/04-check-license/main.py
```

기본 출력:

```text
확인 페이지: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
기록한 라이선스: 확인 전
다른 모델은 그 모델의 카드와 조건을 따로 확인합니다.
```

## 코드 처리 순서

1. 카드의 조건 표시를 직접 찾습니다.
2. 확인한 페이지 주소와 라이선스 문자열을 적습니다.
3. 다른 모델에도 같은 조건을 자동 적용하지 않습니다.

## 직접 바꾸기

공식 카드의 라이선스 표시와 대조하여 기록하세요. 이 코드는 현재 조건을 자동 검증하는 프로그램이 아닙니다.

바꾸기 전:

```python
LICENSE = "확인 전"
```

바꾼 모습:

```python
LICENSE = "Apache-2.0"
```

같은 이름의 값을 아래에 새로 추가하지 말고 원래 줄을 교체합니다. 저장 후 다시 실행해 입력·함수·출력 중 어느 부분이 달라졌는지 읽습니다.

<details>
<summary>풀이와 수정 후 결과</summary>

[solution.py](solution.py)는 위 요구사항의 풀이입니다. 먼저 직접 바꾼 뒤 비교합니다. 준비 함수 전체를 새로 구현할 필요는 없습니다.

```text
확인 페이지: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
기록한 라이선스: Apache-2.0
다른 모델은 그 모델의 카드와 조건을 따로 확인합니다.
```

제공한 입력이 같으면 위 결과를 확인할 수 있습니다. 이 실습 자체는 모델을 다운로드하지 않습니다.

</details>

[← 이전 랩](../03-check-model-id/README.md) · [직접 코딩·워크숍·과제](../../README.md)
