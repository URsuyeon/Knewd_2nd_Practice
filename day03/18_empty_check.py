# 18_empty_check.py

name = input("이름: ").strip()

if not name:
    print("⚠ 빈 입력")

# None vs 0 구분
last_event = None

if last_event is None:
    print("이벤트 없음")
elif last_event == 0:
    print("점수 0")
