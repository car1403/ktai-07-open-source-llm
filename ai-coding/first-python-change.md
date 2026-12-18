# 07부터 참고 · Codex로 Python 한 줄 수정

![기존 인사말을 출력하는 print 줄과 Codex가 변경한 출력 문구를 나란히 비교](../assets/images/codex-review.png)

1. 현재 07 폴더의 outputs를 엽니다. 없으면 탐색기의 New Folder로 만듭니다. 그 안에 New File로 codex-practice.py를 만들고 아래 코드를 적어 ▶로 실행합니다.

```python
print("안녕하세요, 생성형 AI 과정입니다!")
```
2. VS Code에서 `outputs/codex-practice.py`를 엽니다. Codex 앱도 같은 교과 폴더를 대상으로 하는지 확인한 뒤 아래 내용을 요청합니다.

> `outputs/codex-practice.py`에서 print가 하는 일을 Python 초보자에게 한 문장으로 설명해 줘. 설명한 뒤 이 파일의 출력 문구만 “Codex와 첫 실습을 완료했습니다!”로 바꿔 줘.

3. [변경 검토](review-and-run.md) 단계대로 파일과 변경 줄을 확인합니다.
4. 파일을 저장하고 오른쪽 위 ▶의 **Run Python File in Terminal**로 다시 실행합니다. 화면에 `Codex와 첫 실습을 완료했습니다!`가 나오면 완료입니다.

## 실습 기록

| 단계 | 내 화면에서 확인할 값 |
|---|---|
| 시작 출력 | 안녕하세요, 생성형 AI 과정입니다! |
| 수정한 파일 | `outputs/codex-practice.py` |
| 바뀐 부분 | `print()`의 따옴표 안 문구 |
| 수정 후 출력 | Codex와 첫 실습을 완료했습니다! |

출력이 그대로라면 파일을 저장했는지, 편집기에 연 파일이 현재 수업 폴더의 파일인지 순서대로 확인하세요. [07 실행 준비](../SETUP.md)
