# 16_list_reference_and_copy.py
# 목표: 참조와 복사의 차이를 코드로 직접 확인한다

# 1. b = a 로 만든 b에 추가하면 a도 바뀌는지 확인
a = [1, 2, 3]
b = a
b.append(4)
print(f"a: {a}")
print(f"b: {b}")
print()

# 2.  세 가지 방법으로 a를 복사: 슬라이싱 / list() / .copy() 
c1 = a[:]
c2 = list(a)
c3 = a.copy()

# c1에 99를 추가해도 a는 그대로인지 확인
c1.append(99)
print(f"a: {a}, c1: {c1}, c2: {c2}, c3: {c3}")
print()

# 3. 기본 명단 base를 지키면서 오늘 투입 명단 today만 복사해서
# "이작업"을 빼고 둘 다 출력
base = ["김안전", "이작업", "박관리"]
today = base.copy()
today.remove("이작업")
print(f"기본 명단: {base}")
print(f"오늘 투입: {today}")