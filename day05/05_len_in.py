# 05_len_in.py
# len()으로 항목 수, in으로 포함 여부를 확인한다.

workers = ["김안전", "이작업", "박관리"]
print(len(workers)) # 3

# in 연산자 - 완전 일치
print("김안전" in workers) # True
print("김" in workers) # False (부분 X)
print("홍길동" not in workers) # True

# 활용: 위험 키워드 매칭
event = "PPE미착용"
danger = ["위험감지", "낙상감지", "PPE미착용"]
if event in danger:
    print("위험 이벤트")