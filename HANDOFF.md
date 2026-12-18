# 07에서 08로 전달하기

[전체 목차](README.md) · [결과 만들기](lessons/README.md#03-학습-전-결과-저장하기)

08의 `data/from-06`에 06에서 같은 실행으로 생성한 `train.jsonl`, `validation.jsonl`, `test.jsonl`을 복사합니다. 이때 07에서 실행한 것과 동일한 `test.jsonl`을 사용합니다. [06 전달 안내](../ktai-06-llm-data-prep/HANDOFF.md)

07의 `baseline-live.jsonl`은 학습 전 비교 기록으로 함께 보관합니다. 03 실습 결과는 `outputs/lesson-03`, my-app 결과는 `outputs/my-app`에서 찾을 수 있습니다. 전달할 기록은 제공 데이터 기준으로 `run_count`와 `source_count`가 모두 6인 실제 출력입니다. 연결 확인 한 건은 별도 파일에 있습니다.

| 기록 항목 | 08에서 대조할 값 |
|---|---|
| `id`, `message`, `expected`, `answer` | 같은 문의·정답과 실제 학습 전 응답 |
| `model`, `input` | 동일한 모델 ID와 분류 지시 |
| `max_new_tokens`, `do_sample` | 생성 토큰 상한과 샘플링 설정 |
| `data_sha256` | 같은 테스트 파일인지 확인할 때 쓰는 값 |

08에서는 기존 평가 코드로 어댑터 적용 전후를 실행합니다. 07의 기록은 같은 사례를 대조할 때 엽니다. [08 과정](../ktai-08-fine-tuning/README.md)
