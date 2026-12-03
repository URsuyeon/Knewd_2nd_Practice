# 04_while.py
# while 조건: 은 "조건이 참인 동안" 블록을 반복 실행한다

count = 0
while count < 5:
    print(f"카운트: {count}")
    count += 1 # 조건 변수 갱신 필수!

# while로 데이터 검증
score = -1
while score < 0 or score > 100:
    score = int(input("점수: "))
print(f"입력: {score}")