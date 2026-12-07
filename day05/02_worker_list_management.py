# 02_worker_list_management.py
# 목표: 명단 리스트를 만들고, 인덱싱으로 정보를 꺼내고, 값을 수정한다

# [조건]
# 1. 명단 workers의 전체 인원을 "전체: ○명"으로 출력
workers = ["김안전", "이작업", "박관리", "정안전"]
print(f"전체: {len(workers)}명")

# 2. 인덱싱으로 첫 번째와 마지막 작업자를 "첫: ○, 마지막: ○"으로 출력
# (마지막은 길이를 몰라도 꺼낼 수 있는 번호로)
print(f"첫: {workers[0]}, 마지막: {workers[-1]}")

# 3. for로 모든 작업자를 " - 이름" 형식으로 출력
for w in workers:
    print(f" - {w}")
print()

# 4.2번 자리 작업자를 "김관리"로 바꾼 뒤 명단 전체 출력
workers[2] = "김관리"
for w in workers:
    print(f" - {w}")

# 확인: 2번 자리는 세 번째 사람이다 (번호는 0부터)