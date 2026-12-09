# 02_basic_function_definition.py
# 목표: 매개변수가 없는 함수부터 3개짜리 함수까지 직접 만들고 호출한다

# 1. show_header() : "=" 16개 + "안전 관제 시스템 v1.0" + "=" 16개
def show_header():
    print("=" * 16 + "안전 관제 시스템 v1.0" + "=" * 16)

show_header()

# 2. greet_worker(name) : "OO님 오늘도 안전한 하루 되세요" - 두 명으로 호출
def greet_worker(name):
    print(f"{name}님 오늘도 안전한 하루 되세요")

greet_worker("김안전")
greet_worker("이작업")

# 3. show_score(score) : "현재 위험 점수: O점" - 45, 82로 호출
def show_score(score):
    print(f"현재 위험 점수: {score}점")

show_score(45)
show_score(82)

# 4. log_event(time, camera, event) : "[09:15] CAM03: PPE미착용" 형식
def log_event(time, camera, event):
    print(f"[{time}] {camera}: {event}")

log_event("09:15", "CAM03", "PPE미착용")
log_event("10:20", "CAM01", "위험구역침범")
