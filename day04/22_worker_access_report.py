# 22_worker_access_report.py
# 목표: 출입 기록 문자열을 나눠 일일 리포트 형식으로 출력하고 입실·퇴실을 센다
# 문제 - "시간|이름|구분" 형식의 출입 기록을 리포트 형식으로 출력하고 입실·퇴실 건수를 세라.

records = ["09:00|김안전|입실", "11:30|김안전|퇴실", "13:00|이작업|입실", "17:40|이작업|퇴실"]
counts = {"입실": 0, "퇴실": 0}

# 출력
# 1. 기록마다 "번호. 시간 화살표 이름 구분"
# 입실은 →, 퇴실은 ←
for i, record in enumerate(records, start=1):
    time, name, action = record.split("|")
    arrow = "→" if action == "입실" else "←"

    counts[action] += 1
    print(f"{i}. {time} {arrow} {name} {action}")

# 2. 마지막에 "입실 O건, 퇴실 O건"
print(f"입실 {counts['입실']}건, 퇴실 {counts['퇴실']}건")
