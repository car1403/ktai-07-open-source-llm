# 07 · 공개 모델을 찾아 직접 실행하기 · 6시간

Hugging Face에서 모델을 확인하고, Python에서 실제 Qwen을 실행한 뒤, 06의 문의로 학습 전 결과를 저장합니다.

| 실습 | 학생이 직접 하는 일 | 시간 |
|---|---|---:|
| [01 · 모델 찾기와 토큰 보기](lessons/README.md#01-모델-찾기와-토큰-보기) | 모델 카드에서 게시자·모델 ID·라이선스를 찾고 한국어 문의의 토큰과 숫자 ID를 출력 | 1.5시간 |
| [02 · 문의 한 건 분류하기](lessons/README.md#02-문의-한-건-분류하기) | 요금·배송·계정 문의와 애매한 문의를 실제로 실행하고 입력과 출력 확인 | 2시간 |
| [03 · 학습 전 결과 저장하기](lessons/README.md#03-학습-전-결과-저장하기) | 06 문의 한 건으로 연결을 확인한 뒤 6건 전체를 실행하고 my-app에서 반복 | 2.5시간 |

01에서는 Python이 Ollama에 요청을 보냈습니다. 이번에는 Python 프로그램 안에서 Transformers로 Qwen을 불러옵니다. 08에서도 같은 모델을 사용합니다. [수업 모델 카드](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)

수업 전에 [설치와 첫 실행](SETUP.md)을 따라 라이브러리와 모델 파일을 준비합니다. [실습 명령](lessons/README.md) · [my-app 통합 복습](my-app/README.md) · [08로 전달](HANDOFF.md)

기존 Part 01·02·03의 랩과 모델 비교는 더 연습할 때 사용합니다. [추가 참고](COURSE-DETAILS.md) · [선택 과제](CHALLENGES.md)
