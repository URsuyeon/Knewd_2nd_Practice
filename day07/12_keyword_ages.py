# 12_keyword_ages.py
# 매개변수=값 형태로 넘기면 순서와 상관없이 넣을 자리를 정할 수 있다

def log(time, camera, event):
    print(f"[{time}] {camera} - {event}")

log("09:15", "CAM03", "PPE미착용") # 위치 인수 : 순서대로
log(event="낙상감지", time="10:20", camera="CAM01") # 키워드 인수 : 순서 상관없음
log("11:00", event="정상", camera="CAM02") # 섞을 때는 위치 인수가 먼저