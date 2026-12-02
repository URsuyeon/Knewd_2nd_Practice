# 19_in.py

# elif 체인 대신 in으로 단축
allowed = ["김안전", "이작업", "박관리"]
name = input("이름: ").strip()
if name in allowed:
    print(f"{name}님 진입 허용")

# 부정 형태: not in
forbidden_zones = ["A구역", "B구역", "C구역"]
zone = input("구역: ").strip()
if zone not in forbidden_zones:
    print("진입 가능")

