# 07_output_formatting_functions.py
# return 없이 print만 하는 함수로 반복되는 출력 형식을 정리한다

# 1. print_header(title) : "=" 40개 / 제목 / "=" 40개
def print_header(title):
    print("=" * 40 + title + "=" * 40)

# 2. print_alert(level, message) : 위험 🚨, 주의 ⚠️, 그 외 ℹ️ → "🚨 [위험] PPE 미착용 감지 - CAM03"
def print_alert(level, message):
    if level == "위험":
        print("🚨 [위험] " + message)
    elif level == "주의":
        print("⚠️ [주의] " + message)
    else:
        print("ℹ️  [그 외] " + message)


# 3. print_worker_card(name, wid, score) : "+" + "-" 28개 + "+" 줄 사이에 이름(ID)과 안전 점수
def print_worker_card(name, wid, score):
    print("+" + "-" * 28 + "+")
    print(f"| {name} ({wid}) | {score} |")
    print("+" + "-" * 28 + "+")

print_header("일일 안전 점검")
print_alert("위험", "PPE 미착용 감지 - CAM03")
print_alert("정보", "점검 완료")
print_worker_card("김안전", "W001", 85)