# 20_hourly_alert_threshould.py
# 목표: 0~23시를 돌며 시간대별 상태 메시지와 경보 기준을 출력한다
# 문제 - 문제 0시부터 23시까지 한 시간씩 돌며 시간대별 상태와 
# 경보 기준을 출력하고, 시간대별 시간 수를 세라.

# 시간대 기준 
# 0~5시 🌙 심야 50점 / 6~8시 🌅 아침 점검 60점
# 9~17시 ☀ 정규 작업 70점 / 18~23시 🌆 야간 60점
counts = {"심야": 0, "아침": 0, "정규": 0, "야간": 0}

# 출력
# 1. 매시간 "00:00 🌙 심야 (경보 기준 50점)"형식 (시는 두 자리)
for hour in range(24):
    if hour < 6:
        part, message, score = "심야", "🌙 심야", 50
    elif hour < 9:
        part, message, score = "아침", "🌅 아침 점검", 60
    elif hour < 18:
        part, message, score = "정규", "☀ 정규 작업", 70
    else:
        part, message, score = "야간", "🌆 야간", 60

    counts[part] += 1
    print(f"{hour:02d}:00 {message} (경보 기준 {score}점)")

# 2. 마지막에 "심야 h, 아침 h, 정규 h, 야간 h"
for part, count in counts.items():
    print(f"{part} {count}h", end=" ")