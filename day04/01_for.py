# 01_for.py
# for 변수 in 컬렉션: 은 컬렉션의 각 항목을 변수에 담아 블록을 반복 실행

workers = ["김안전", "이작업", "박관리"]

for worker in workers:
    print(f"{worker} 점검 중...")

# 문자열도 글자별 순회 가능
for ch in "CAM01":
    print(ch)

# range로 횟수 반복
for i in range(5):
    print(f"{i}번째")