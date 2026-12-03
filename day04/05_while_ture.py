# 05_while_ture.py
# while True: 는 "영원히 반복"하는 무한 루프를 만들고 break로 종료한다

while True:
    answer = input("계속? (q로 종료): ").strip()
    if answer == "q":
        print("종료")
        break # while 빠져나감
    print(f"입력: {answer}")