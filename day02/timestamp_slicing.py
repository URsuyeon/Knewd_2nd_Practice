#timestamp_slicing.py

timestamp = "2026-04-30 09:15:23"
# 1. 표준 형식 분리 
print(f"timestamp: {timestamp}")
print(f"{timestamp[:4]}년 {timestamp[5:7]}월 {timestamp[8:11]}일 {timestamp[11:13]}시 {timestamp[14:16]}분 {timestamp[17:]}초")

# 2. 음수 인덱스
log = timestamp + " " + "SAFE"
print(f"\nlog: {log}")
print(log[:21])
print(log[22:])
print(log[-4:])

# 3. 스탭 활용 
print(f"\ntimestamp: {timestamp}")
print(timestamp[::-1])
print(timestamp[::2])
