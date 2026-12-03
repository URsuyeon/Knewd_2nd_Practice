# 02_range.py
# range(시작, 끝, 스텝) 은 시작부터 끝 직전까지 스텝 간격으로 정수를 만든다

# 3가지 형태
list(range(5)) # [0, 1, 2, 3, 4]
list(range(2, 6)) # [2, 3, 4, 5]
list(range(0, 10, 2)) # [0, 2, 4, 6, 8]
list(range(10, 0, -1)) # [10, 9, ..., 1] 역순

# for에 직접 사용
for hour in range(0, 24):
    print(f"{hour:02d}시 점검")
