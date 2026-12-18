# 수업 후 워크숍 · 입력과 정답을 분리해 확인

[← 파트 목차](../README.md)

06 자료를 쓰기 전 딕셔너리 한 건으로 연습합니다. make_prompt에 message만 전달하고 category는 따로 출력하세요.

필요한 값은 직접 기록하고 먼저 코드를 작성합니다. 파일은 07 최상위 baseline.py와 같은 높이에 workshop-part02.py로 저장합니다. 앞 파트 파일을 덮어쓰지 않습니다.

```powershell
py workshop-part02.py
```

제출·기록할 내용은 수정한 입력, 실행 모드, 실제 출력, 결과 해석입니다. 코드 블록 경계의 python 표시는 파일에 넣지 않습니다.

<details>
<summary>풀이 예시</summary>

```python
from model_tools import make_prompt
row = {"id": "W-1", "message": "배송 날짜를 알고 싶어요.", "category": "배송"}
prompt = make_prompt(row["message"])
print("모델 입력:", prompt)
print("사람 정답:", row["category"])
```

브라우저에서 찾은 정보와 실제 모델 응답은 학생의 확인 결과를 기록합니다. 예시 문자열을 실행했다고 실제 모델 검증이 된 것은 아닙니다.

</details>
