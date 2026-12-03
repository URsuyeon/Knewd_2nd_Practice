# 13_worker_ppe_compliance_count.py
# 목표: for + if로 헬멧 미착용 작업자 수를 세고 이름을 출력한다

workers = ["김안전", "이작업", "박관리", "정안전"]
helmets = [True, False, True, False]
vests = [True, True, False, False]

# 1. 헬멧 미착용 수를 센다 
no_helmet = 0

# 2. 미착용자는 "X 이름 헬멧 미착용" 출력
for i in range(len(workers)):
    if not helmets[i]:
        print(f"X {workers[i]} 헬멧 미착용")
        no_helmet += 1

# 3. "미착용 O명 / 전체 O명" 출력
print(f"미착용 {no_helmet}명 / 전체 {len(workers)}명")

# 4. 헬멧과 조끼를 모두 착용한 사람 수를 세어 "완전 착용 O명" 출력
full_ppe = 0
for i in range(len(workers)):
    if helmets[i] and vests[i]:
        full_ppe += 1

print(f"완전 착용 {full_ppe}명")
