# 짧은 직접 코딩 · 가중치 어림값 계산

> 선택 참고입니다. 현재 기본은 파트 README의 practice.py 흐름을 따릅니다.

[← 파트 목차](README.md)

PARAMETERS=100, BYTES_PER_VALUE=2를 사용해 200바이트를 출력하세요. 이후 4바이트로 바꿉니다.

File → New Text File로 만들고 part-01/mini_practice.py에 저장합니다. ▶로 실행하거나 07 최상위 터미널에서 아래 명령을 사용합니다.

```powershell
py part-01/mini_practice.py
```

<details>
<summary>풀이</summary>

```python
PARAMETERS = 100
BYTES_PER_VALUE = 2
weight_bytes = PARAMETERS * BYTES_PER_VALUE
print("가중치:", str(weight_bytes) + "바이트")
```

입력값을 한 곳 바꿔 결과를 다시 비교합니다. 다운로드 없는 기초 문법 실습입니다.

</details>
