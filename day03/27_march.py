# 27.march.py

event_type = input("이벤트 유형: ").strip()

match event_type:
    case "위험감지":
        print("🚨 위험")
    case "PPE미착용":
        print("⚠ PPE")
    case "정상":
        print("✓ 정상")
    case _: # default
        print("? 알 수 없음")