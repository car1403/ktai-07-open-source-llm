# 모델 카드에서 찾은 정보 기록

[← 파트 목차](../../README.md) · [배우는 내용](../../lesson.md)

## 먼저 이해하기

브라우저에서 실제 카드를 열고 정보가 어디 있는지 찾습니다. 이 코드는 웹 페이지를 자동 조회하지 않습니다.

![실습 흐름](../../../assets/images/tools-and-files.svg)

## 실행하고 읽기

[main.py](main.py)의 입력값과 한글 주석을 읽고 ▶ Run Python File in Terminal로 실행합니다. 실제 실행 옵션은 터미널을 사용합니다. 07 최상위의 활성화된 환경에서 Windows는 py, macOS는 python을 사용합니다.

```powershell
py part-01/labs/01-read-card/main.py
```

기본 출력:

```text
모델 ID: Qwen/Qwen2.5-0.5B-Instruct
용도 메모: 확인 전
공식 카드: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
```

## 코드 처리 순서

1. 카드를 브라우저로 열고 확인합니다.
2. MODEL_ID·PURPOSE에 직접 읽은 내용을 적습니다.
3. 출력한 메모와 원본 페이지를 대조합니다.

## 직접 바꾸기

공식 카드를 읽고 이 모델의 용도를 한 문장으로 기록하세요. 다른 모델은 새 다운로드 없이 카드만 비교합니다.

바꾸기 전:

```python
PURPOSE = "확인 전"
```

바꾼 모습:

```python
PURPOSE = "지시를 따라 텍스트를 생성하는 모델"
```

같은 이름의 값을 아래에 새로 추가하지 말고 원래 줄을 교체합니다. 저장 후 다시 실행해 입력·함수·출력 중 어느 부분이 달라졌는지 읽습니다.

<details>
<summary>풀이와 수정 후 결과</summary>

[solution.py](solution.py)는 위 요구사항의 풀이입니다. 먼저 직접 바꾼 뒤 비교합니다. 준비 함수 전체를 새로 구현할 필요는 없습니다.

```text
모델 ID: Qwen/Qwen2.5-0.5B-Instruct
용도 메모: 지시를 따라 텍스트를 생성하는 모델
공식 카드: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
```

제공한 입력이 같으면 위 결과를 확인할 수 있습니다. 이 실습 자체는 모델을 다운로드하지 않습니다.

</details>

[다음 랩 →](../02-compare-sizes/README.md)
