# 03_log_parser_and_rebuilder.py

# 1. 샘플 로그 정의 - "[2026-04-30 09:15:23]CAM01|위험감지|78|김안전"
log = "[2026-04-30 09:15:23]CAM01|위험감지|78|김안전"
print(f"log: {log}")

# 2. 시각 부분 분리 - find(']')로 추출, split으로 날짜-시간 분해
timestamp = log[1:log.find(']')]
date_time = timestamp.split(' ')
date = date_time[0]
time = date_time[1]

print(f"시각: {timestamp}")
print(f"날짜: {date}")
print(f"시간: {time}")

# 3. 카메라 부분 분리 - find('|')로 추출
camera = log[log.find(']')+1:log.find('|')] 
print(f"카메라: {camera}")