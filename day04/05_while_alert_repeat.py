# 05_while_alert_repeat.py
# 목표: while 반복문으로 횟수와 조건 기반 반복을 직접 작성한다

count = 0
while count < 5:
    print(f"알림 #{count + 1}")
    count += 1

# (2) 조건을 만족할 때까지 : 누적 100 이상이 될 때까지 25씩
total = 0
while total < 100:
    total += 25
    print(f"누적 {total}")

# (3) 카운트다운
sec = 3
while sec > 0:
    print(f"대피 {sec}초 전")
    sec -= 1
print("대피 시작")