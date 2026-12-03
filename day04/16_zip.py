# 16_zip.py
# zip(컬렉션A, 컬렉션B) 는 두 컬렉션을 짝지어 "튜플 쌍"을 만든다

workers = ["김안전", "이작업", "박관리"]
scores = [78, 65, 92]

for name, score in zip(workers, scores):
    print(f"{name}: {score}점")

# 3개 이상 가능 / 길이 다르면 짧은 쪽 기준
# enumerate + zip

for i, (name, sc) in enumerate(zip(workers, scores), 1):
    print(f"{i}. {name}: {sc}")