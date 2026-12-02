# 15_logic.py

has_helmet = True
has_vest = False

print(has_helmet and has_vest) # False - 하나가 거짓
print(has_helmet or has_vest) # True - 하나가 참

if has_helmet and has_vest:
    print("진입 허용")
else:
    print("PPE 미비 - 진입 차단")