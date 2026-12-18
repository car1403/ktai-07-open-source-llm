# Part 03 · 06 데이터로 학습 전 결과 남기기

[전체 목차](../README.md) · [환경 준비](../SETUP.md) · [배우는 내용](lesson.md)

현재 기본 진도는 [6시간 실습](../lessons/README.md)입니다. 아래는 기존 랩을 더 연습할 때 봅니다.

| 순서 | 추가 랩 |
|---|---|
| 1 | [06의 문의와 정답 한 건 읽기](labs/01-read-sample/README.md) |
| 2 | [한 건에서 두 건으로 늘리기](labs/02-run-batch/README.md) |
| 3 | [한 사례의 판단 이유 적기](labs/03-count-matches/README.md) |
| 4 | [준비된 함수로 기준 결과 저장하기](labs/04-save-baseline/README.md) |

기본 파일은 practice.py, 확인 답안은 practice_solution.py입니다. 명령 옵션 대신 USE_REAL_MODEL 값을 사용합니다. 토크나이저 준비·관찰은 실제 토크나이저를 읽고, 생성 랩만 False/True로 나눕니다. 준비 파일 내부를 전부 구현하지 않습니다.

[쉬운 워크숍](workshops/README.md) · [짧은 과제](assignment/README.md) · [선택 챌린지](challenges/README.md)

06 파일이 있으면 각 실행 파일의 DATA_FILE을 data/from-06/test.jsonl로 맞춥니다. 한 파일의 변수를 바꿔도 다른 파일은 자동 변경되지 않습니다. 첫 기록은 한두 문의의 기준 결과이며 전체 데이터 성능이 아닙니다. 08에는 같은 06 test와 모델·지시·생성 조건을 사용합니다.
