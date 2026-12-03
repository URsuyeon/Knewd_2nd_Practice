# 15_worker_enumerate.py
# 목표: enumerate로 인덱스와 함께 작업자 정보를 번호 매겨 출력한다

workers = ["김안전", "이작업", "박관리", "정안전", "최작업"]
# 1. enumerate로 1번 부터 "O번 작업자: 이름" 출력
for i, name in enumerate(workers, start=1):
    print(f"{i}번 작업자: {name}")

# 2. 진행 표시 "[1/5] 이름 점검 중..." 형식으로 출력
print()
for i, name in enumerate(workers, start=1):
    print(f"[{i}/{len(workers)}] {name} 점검 중...")

# 3. 첫 번째는 "이름 - 첫 점검", 마지막은 "이름-마지막 점검"
print()
for i, name in enumerate(workers, start=1):
    if i == 1:
        print(f"{name} - 첫 점검")
    elif i == len(workers):
        print(f"{name} - 마지막 점검")
    else:
        print(f"{name} - 점검 중...")
