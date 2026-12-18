# 짧은 직접 코딩 · 새 토큰만 남기기

> 선택 참고입니다. 현재 기본은 파트 README의 practice.py 흐름을 따릅니다.

[← 파트 목차](README.md)

입력 [1, 2]와 전체 [1, 2, 7, 8]에서 [7, 8]만 출력하세요.

File → New Text File로 만들고 part-02/mini_practice.py에 저장합니다. ▶로 실행하거나 07 최상위 터미널에서 아래 명령을 사용합니다.

```powershell
py part-02/mini_practice.py
```

<details>
<summary>풀이</summary>

```python
input_ids = [1, 2]
full_output = [1, 2, 7, 8]
new_tokens = full_output[len(input_ids):]
print("새 토큰:", new_tokens)
```

입력값을 한 곳 바꿔 결과를 다시 비교합니다. 다운로드 없는 기초 문법 실습입니다.

</details>
