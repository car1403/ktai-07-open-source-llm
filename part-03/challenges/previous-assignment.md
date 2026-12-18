# 과제 · 기준 결과의 모드와 건수 확인

[← 파트 목차](../README.md)

baseline.py를 실행한 뒤 저장 파일에서 ID·모드·응답을 읽고 총 건수를 출력하세요. 기본 데모는 성능을 계산하지 않습니다. 실제 파일은 FILE_NAME을 baseline-live.jsonl로 바꿔 읽습니다.

필요한 값은 직접 기록하고 먼저 코드를 작성합니다. 파일은 07 최상위 baseline.py와 같은 높이에 homework-part03.py로 저장합니다. 앞 파트 파일을 덮어쓰지 않습니다.

```powershell
py homework-part03.py
```

제출·기록할 내용은 수정한 입력, 실행 모드, 실제 출력, 결과 해석입니다. 코드 블록 경계의 python 표시는 파일에 넣지 않습니다.

<details>
<summary>풀이 예시</summary>

```python
import json
from model_tools import ROOT
FILE_NAME = "baseline-demo.jsonl"
path = ROOT / "outputs" / FILE_NAME
lines = path.read_text(encoding="utf-8").splitlines()
count = 0
for line in lines:
    if line.strip() == "":
        continue
    row = json.loads(line)
    print(row["id"], row["mode"], row["answer"])
    count = count + 1
print("건수:", count)
```

브라우저에서 찾은 정보와 실제 모델 응답은 학생의 확인 결과를 기록합니다. 예시 문자열을 실행했다고 실제 모델 검증이 된 것은 아닙니다.

</details>
