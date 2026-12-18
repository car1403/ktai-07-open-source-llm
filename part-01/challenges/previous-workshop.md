# 수업 후 워크숍 · 모델 카드 비교 기록

[← 파트 목차](../README.md)

브라우저에서 Qwen과 다른 모델 한 장의 카드를 읽습니다. 다운로드 없이 전체 ID·용도·조건을 각 한 줄로 기록합니다. 코드가 확인을 대신하지 않습니다.

필요한 값은 직접 기록하고 먼저 코드를 작성합니다. 파일은 07 최상위 baseline.py와 같은 높이에 workshop-part01.py로 저장합니다. 앞 파트 파일을 덮어쓰지 않습니다.

```powershell
py workshop-part01.py
```

제출·기록할 내용은 수정한 입력, 실행 모드, 실제 출력, 결과 해석입니다. 코드 블록 경계의 python 표시는 파일에 넣지 않습니다.

<details>
<summary>풀이 예시</summary>

```python
records = [
    {"model": "Qwen/Qwen2.5-0.5B-Instruct", "checked": True},
    {"model": "직접 찾은 전체 모델 ID", "checked": False},
]
for row in records:
    if row["checked"]:
        print(row["model"], "카드 확인")
    else:
        print(row["model"], "직접 확인 필요")
```

브라우저에서 찾은 정보와 실제 모델 응답은 학생의 확인 결과를 기록합니다. 예시 문자열을 실행했다고 실제 모델 검증이 된 것은 아닙니다.

</details>
