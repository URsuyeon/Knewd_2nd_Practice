# 16_multi_return.py
# return a, b는 튜플 하나를 돌려주고, 받는 쪽은 언패킹으로 나눠 받는다

def min_max(scores):
    return min(scores), max(scores) # 튜플 (최저, 최고)로 돌려준다

low, high = min_max([78, 65, 92, 45]) # 5일차 언패킹으로 받는다
print(low, high) # 45 92

result = min_max([50, 60])
print(result, type(result)) # (50, 60) <class 'tuple'>