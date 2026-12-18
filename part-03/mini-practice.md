# 짧은 직접 코딩 · 허용 분류와 정답 비교

> 선택 참고입니다. 현재 기본은 파트 README의 practice.py 흐름을 따릅니다.

[← 파트 목차](README.md)

ANSWER=배송, EXPECTED=계정일 때 허용 분류 여부와 정답 일치를 각각 출력하세요.

File → New Text File로 만들고 part-03/mini_practice.py에 저장합니다. ▶로 실행하거나 07 최상위 터미널에서 아래 명령을 사용합니다.

```powershell
py part-03/mini_practice.py
```

<details>
<summary>풀이</summary>

```python
ANSWER = "배송"
EXPECTED = "계정"
labels = ["요금", "배송", "계정"]
print("허용 분류:", ANSWER in labels)
print("정답 일치:", ANSWER == EXPECTED)
```

입력값을 한 곳 바꿔 결과를 다시 비교합니다. 다운로드 없는 기초 문법 실습입니다.

</details>
