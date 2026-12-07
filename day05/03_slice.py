# 03_slice.py
# 리스트[시작:끝:스탭]은 부분 리스트를 잘라서 새 리스트로 변환

scores = [78, 85, 92, 65, 70, 88]

print(scores[0:3]) # [78, 85, 92]
print(scores[:3]) # 처음부터 3 직전까지
print(scores[-3:]) # 마지막 3개
print(scores[::2]) # 한 칸씩 건너뛰기
print(scores[::-1]) # 역순!

# 부분을 교체
scores[1:3] = [100, 100]