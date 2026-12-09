# 15_variable_length_arguments.py
# 목표: 개수가 정해지지 않은 인수를 받는 함수를 만들어 여러 방식으로 호출한다

# 1. greet_workers(*names) : 몇 명이든 받아 "총 ○명 점검 시작"과 한 명씩 인사 출력
def greet_workers(*names):
    print(f"총 {len(names)}명 점검 시작")
    for name in names:
        print(f"{name}님, 안전한 하루 보내십시오.")

greet_workers("김안전", "이작업")
greet_workers("박관리", "정안전", "최현장")

# 2. calc_team_score(team, *scores) : 
# 팀 이름 + 점수 n개 → "A팀: 평균 ○, 최고 ○, 최저 ○"
def calc_team_score(team, *scores):
    print(f"{team}: 평균 {sum(scores) / len(scores):.1f}, 최고 {max(scores)}, 최저 {min(scores)}")

calc_team_score("A팀", 78, 65, 92)
calc_team_score("B팀", 85, 70)


# configure_alert(**options) : 기본 설정 {threshold 70, sound True, repeat 1}에
# 받은 옵션만 덮어써서 출력
def configure_alert(**options):
    settings = {"threshold": 70, "sound": True, "repeat": 1}
    settings.update(options)
    print(settings)

configure_alert()
configure_alert(threshold=80, repeat=3)