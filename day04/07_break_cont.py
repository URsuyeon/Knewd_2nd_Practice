# 07_break_cont.py
# break는 "반복문 즉시 종료", continue는 "현재 반복만 건너뛰고 다음으로"

# break - 즉시 종료
for n in [1, 2, 3, 4, 5, 6, 7]:
    if n > 4:
        break
    print(n) # 1, 2, 3, 4
    
# continue - 현재 반복 건너뛰기
for n in [1, 2, 3, 4, 5]:
    if n % 2 == 0:
        continue
    print(n) # 1, 3, 5