# 13_keyword_argument_functions.py
# 목표: 위치 인수와 키워드 인수를 섞어 읽기 쉬운 호출을 만든다

# 1. log(time, camera, event, score, worker)를 위치 인수로 한 번 호출
def log(time, camera, event, score, worker):
    print(f"[{time}] {camera} - {event} - {score} - {worker}")

log("09:15", "CAM03", "PPE미착용", 72, "이작업")


# 2. 같은 함수를 키워드 인수로, 순서를 바꿔 한 번 호출
log(worker="김안전", score=45, event="정상", camera="CAM01", time="11:30")
    
# 3. alert(message, level="주의", camera=None, time=None)
def alert(message, level="주의", camera=None, time=None):
    result = f"⚠️  [{level}] {message}"
    if camera:
        result += f" / {camera}"
    if time:
        result += f" / {time}"
    print(result)

# camera·time은 None이 아닐 때만 " / 값"을 뒤에 붙인다
alert("조끼 미착용")
alert("낙상 감지", level="위험", camera="CAM02")
alert("점검 완료", time="18:00")