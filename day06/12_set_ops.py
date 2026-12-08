# 12_set_ops.py
# add, remove로 추가·삭제, |, &, - 로 집합 연산

morning = {"김안전", "이작업", "박관리"}
afternoon = {"박관리", "정안전", "최작업"}

# 집합 연산
all_workers = morning | afternoon # 합집합
both = morning & afternoon # 교집합
only_m = morning - afternoon # 차집합

# PPE 검사 (차집합)
required_ppe = {"김안전", "이작업", "박관리"}
worker_ppe = {"김안전", "이작업", "박관리"}
missing = required_ppe - worker_ppe