# 08_safe_list_deletion.py
# 목표:remove는 값으로, pop은 위치로 삭제하는 패턴을 익힌다

workers = ["김안전", "이작업", "박관리"]

# 1. "박관리", "홍길동"을 차례로 치우되, 명단에 있을 때만 지운다
# 있으면 "O 삭제", 없으면 "O 없음"

for worker in ["박관리", "홍길동"]:
    if worker in workers:
        workers.remove(worker)
        print(f"{worker} 삭제")
    else:
        print(f"{worker} 없음")
print(workers)
print()

# 2. 처리 큐가 빌 때까지 앞에서부터 하나씩 꺼내 "처리: O"출력
queue = ["A", "B", "C"]

while queue:
    item = queue.pop(0)
    print(f"처리: {item}")
print()

# 3. 로그 0번을 del로 지우고 출력, claer로 모두 지우고 출력
logs = ["로그1", "로그2", "로그3"]

del logs[0]
print(logs)

logs.clear()
print(logs)
