# 모델 ID의 게시자와 이름 구분

[← 파트 목차](../../README.md) · [배우는 내용](../../lesson.md)

## 먼저 이해하기

모델 ID는 게시자/저장소 이름입니다. 슬래시 유무만으로 실제 존재 여부나 접근 권한까지 확인할 수는 없습니다.

## 실행하고 읽기

[main.py](main.py)의 입력값과 한글 주석을 읽고 ▶ Run Python File in Terminal로 실행합니다. 실제 실행 옵션은 터미널을 사용합니다. 07 최상위의 활성화된 환경에서 Windows는 py, macOS는 python을 사용합니다.

```powershell
py part-01/labs/03-check-model-id/main.py
```

기본 출력:

```text
게시자를 포함한 전체 모델 ID를 확인하세요.
```

## 코드 처리 순서

1. 전체 ID 문자열에서 /를 찾습니다.
2. 첫 슬래시 기준으로 게시자와 이름을 나눕니다.
3. 문자열 모양 확인과 실제 저장소 존재 검증은 다릅니다.

## 직접 바꾸기

게시자가 포함된 전체 모델 ID로 고치고 두 부분을 확인하세요.

바꾸기 전:

```python
MODEL_ID = "Qwen2.5-0.5B-Instruct"
```

바꾼 모습:

```python
MODEL_ID = "Qwen/Qwen2.5-0.5B-Instruct"
```

같은 이름의 값을 아래에 새로 추가하지 말고 원래 줄을 교체합니다. 저장 후 다시 실행해 입력·함수·출력 중 어느 부분이 달라졌는지 읽습니다.

<details>
<summary>풀이와 수정 후 결과</summary>

[solution.py](solution.py)는 위 요구사항의 풀이입니다. 먼저 직접 바꾼 뒤 비교합니다. 준비 함수 전체를 새로 구현할 필요는 없습니다.

```text
게시자: Qwen
이름: Qwen2.5-0.5B-Instruct
```

제공한 입력이 같으면 위 결과를 확인할 수 있습니다. 이 실습 자체는 모델을 다운로드하지 않습니다.

</details>

[← 이전 랩](../02-compare-sizes/README.md) · [다음 랩 →](../04-check-license/README.md)
