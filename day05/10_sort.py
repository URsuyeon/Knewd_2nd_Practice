# 10_sort.py
# sort는 원본을 정렬, sorted는 새 리스트를 만들어 반환

scores = [78, 85, 65, 92, 70]

# sort - 원본 직접 정렬
scores.sort() # [65, 70, 78, 85, 92]
scores.sort(reverse=True) # 내림차순

# sorted - 원본은 그대로, 정렬된 새 리스트
raw = [78, 85, 65]
new_scores = sorted(raw) # raw는 그대로

# 문자열은 가나다순
names = ["박관리", "김안전", "이작업"]
names.sort()