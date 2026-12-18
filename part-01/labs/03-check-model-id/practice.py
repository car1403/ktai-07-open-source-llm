# 기본 실습: 게시자와 모델 이름 구분하기
publisher = "Qwen"
model_name = "Qwen2.5-0.5B-Instruct"
# / 앞은 게시자, 뒤는 저장소 이름입니다.
model_id = publisher + "/" + model_name
print("전체 ID:", model_id)
