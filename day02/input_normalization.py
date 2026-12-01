# input_normalization.py
# 1. 공백 제거 효과 확인
text = "        김안전     "
print(f"원본: [{text}]")
print(f"공백 제거: [{text.strip()}]")
print(f"왼쪽 공백 제거: [{text.lstrip()}]")
print(f"오른쪽 공백 제거: [{text.rstrip()}]")

#2. 카메라 ID 대문자 정규화
raw = "Cam01"
print()
print(f"원본: {raw}")
print(f"대문자 정규화: {raw.strip().upper()}")
print(f"소문자 정규화: {raw.strip().lower()}")

#3. y/n 입력 정규화
# Y, y, Yes, YES
# N, n, No, NO
raw_1 = "   Y"
raw_2 = " y "
raw_3 = "Yes"
raw_4 = "YES"
raw_5 = "N"
raw_6 = " n "
raw_7 = "No "
raw_8 = "  NO"

def check_input(raw):
    normalized = raw.strip().lower()

    is_yes = normalized == "y" or normalized == "yes"
    is_no = normalized == "n" or normalized == "no"
    print(f"원본: '{raw}'")
    print(f"정규화: '{normalized}'")
    print(f"Yes: {is_yes}, No: {is_no}\n")


print()
check_input(raw_1)
check_input(raw_2)
check_input(raw_3)
check_input(raw_4)
check_input(raw_5)
check_input(raw_6)
check_input(raw_7)
check_input(raw_8)