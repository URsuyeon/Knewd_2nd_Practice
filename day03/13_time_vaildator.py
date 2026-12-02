# 13_time_vaildator.py

hour = int(input("시각 (0-23): "))

in_main = 9 <= hour < 18
in_overtime = 18 <= hour < 22

if in_main: print("정규 작업")
elif in_overtime: print("연장 근무")
else: print("야간/심야")