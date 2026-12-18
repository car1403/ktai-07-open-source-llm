# 수업 후 워크숍 · 형식 오류와 내용 오류 구분

[← 파트 목차](../README.md)

아래 두 응답은 모두 정확 일치가 아닙니다. 첫 응답은 설명이 붙은 형식 차이, 두 번째는 다른 분류를 답한 내용 오류인지 직접 판단하세요.

필요한 값은 직접 기록하고 먼저 코드를 작성합니다. 파일은 07 최상위 baseline.py와 같은 높이에 workshop-part03.py로 저장합니다. 앞 파트 파일을 덮어쓰지 않습니다.

```powershell
py workshop-part03.py
```

제출·기록할 내용은 수정한 입력, 실행 모드, 실제 출력, 결과 해석입니다. 코드 블록 경계의 python 표시는 파일에 넣지 않습니다.

<details>
<summary>풀이 예시</summary>

```python
expected = "배송"
answers = ["배송입니다.", "요금"]
for answer in answers:
    print("응답:", answer, "정확 일치:", answer == expected)
print("형식 차이와 내용 오류는 사람이 원문을 읽고 분리합니다.")
```

브라우저에서 찾은 정보와 실제 모델 응답은 학생의 확인 결과를 기록합니다. 예시 문자열을 실행했다고 실제 모델 검증이 된 것은 아닙니다.

</details>
