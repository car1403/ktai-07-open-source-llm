# 교육용 어림값입니다. 공식 카드의 정확한 파라미터 수와 구분합니다.
# 숫자 사이 _는 읽기 편한 구분 기호입니다. 계산 값은 500000000과 같습니다.
PARAMETERS = 500_000_000
# 오늘 바꿀 곳: 한 값이 차지한다고 가정한 바이트 수입니다.
BYTES_PER_VALUE = 4
weight_bytes = PARAMETERS * BYTES_PER_VALUE
weight_gb = weight_bytes / 1_000_000_000
print("가정 바이트/값:", BYTES_PER_VALUE)
print("가중치 어림값 GB:", weight_gb)
print("실행에는 입력·계산 공간 등이 추가로 필요합니다.")
