# 20_whitelist_check.py

allowed = ["김안전", "이작업", "박관리"]
restricted = ["A동 옥상", "고압설비실"]

name = input("이름: ").strip()
zone = input("구역: ").strip()

if name not in allowed: print("✗ 미등록")
elif zone in restricted: print(f"⚠ 제한")
else: print(f"✓ 진입 허용")