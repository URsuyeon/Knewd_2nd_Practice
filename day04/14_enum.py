# 14_enum.py
# enumerate(컬렉션) 은 (인덱스, 항목) 쌍을 만들어 인덱스와 값을 동시에 사용

workers = ["김안전", "이작업", "박관리"]

# 기본 (0부터)
for i, name in enumerate(workers):
    print(f"{i}: {name}")

# start=1로 1부터
for n, name in enumerate(workers, start=1):
    print(f"{n}번: {name}")
    
# range(len()) 패턴 대체 권장