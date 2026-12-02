# 16_ppe_full_check.py

h = input("헬멧? (y/n): ").lower() == "y"
v = input("조끼? (y/n): ").lower() == "y"
m = input("마스크? (y/n): ").lower() == "y"

if h and v and m:
    print("✓ 모든 PPE 착용")
    
# bool 산술 - 착용 개수
print(f"착용 {h+v+m}/3")