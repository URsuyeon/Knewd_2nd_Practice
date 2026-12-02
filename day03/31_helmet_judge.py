# 31_helmet_judge.py
# 목표: 오늘 배운 조건문으로 안전모 착용 판정기를 만들어 현장 관제 노트에 저장한다

name = input("작업자 이름: ").strip()
helmet = input("안전모 착용? (y/n): ").strip().lower() == "y"
zone = input("작업 구역: ").strip()
high_zones = ["고소작업장", "크레인 하부"]
normal_zones = ["일반작업장", "자재창고", "통로"]

if not name:
    print("🟥 오류: 작업자 이름 없음")
elif zone not in normal_zones + high_zones:
    print("🟥 오류: 미등록 작업 구역")
elif zone in high_zones and not helmet:
    print(f"🟥 [{zone}] {name} - 진입 금지 (안전모 미착용)")
else:
    print(f"🟩 [{zone}] {name} - 진입 허용")
