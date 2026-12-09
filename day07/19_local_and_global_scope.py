# 19_local_and_global_scope.py

# 목표: 지역 변수와 전역 변수가 어떻게 움직이는지 직접 확인한다

THRESHOLD = 70

# 1. judge(score) : 전역 상수 THRESHOLD로 판정, 밖에서 지역 변수를 출력하면 NameError
def judge(score):
    inside = score >= THRESHOLD
    return inside

print(judge(80))
print()


# 2. global 없이 함수 안에서 count = 100 → 밖의 count는 그대로인지 확인
count = 0
def increment_local():
    count = 100
    print(f"함수 내부: {count}")

increment_local()
print(f"global 없이: {count}")
print()


# 3. global count를 써서 1 더하기
def increment_global():
    global count
    count += 1
    print(f"함수 내부: {count}")

increment_global()
print(f"global 사용: {count}")
print()

# 4. 권장 방법 : 값을 받아 1 더한 값을 return하고 밖에서 다시 담기
def increment(value):
    return value + 1

count = increment(count)
print(f"권장 방법: {count}")