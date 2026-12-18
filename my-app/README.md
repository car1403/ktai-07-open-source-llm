# my-app · 학습 전 결과 저장 복습

[전체 목차](../README.md) · [03 실습](../lessons/README.md#03-학습-전-결과-저장하기) · [08로 전달](../HANDOFF.md)

06에서 복사한 `data/from-06/test.jsonl`을 준비합니다. 07 최상위 폴더에서 가상환경을 활성화하고 실행합니다.

```bash
python my-app/run_baseline.py
```

1. [run_baseline.py](run_baseline.py)에서 `data_file`과 `output_dir`를 찾습니다. 먼저 `preview = True`로 한 건을 실행합니다.
2. 첫 문의의 결과를 읽은 뒤 `preview = False`로 바꿔 전체를 실행합니다.
3. `outputs/my-app/baseline-live.jsonl`의 문의 ID·정답·실제 응답을 03 실습 결과와 비교합니다. 연결 확인 결과는 `baseline-preview-live.jsonl`에서 볼 수 있습니다.
