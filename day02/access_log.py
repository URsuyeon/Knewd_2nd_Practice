# access_log.py
worker_id = input("작업자 ID: ")
worker_name = input("이름: ")
hour = int(input("시: "))
minute = int(input("분: "))
zone = input("구역: ")

# 자릿수 맞추기 - 02d는 2자리
time_str = f"{hour:02d}:{minute:02d}"

# 표준 형식 로그
print(f"[{time_str}] [{zone}] {worker_id}|{worker_name}")