# 22_lamda.py
# lambda 매개변수: 식 은 이름 없는 한 줄 함수, 주로 sorted의 key로 쓴다

workers = [("김안전", 78), ("이작업", 92), ("박관리", 65)]

def by_score(w):
    return w[1]
    
print(sorted(workers, key=by_score)) # def로 만든 기준
print(sorted(workers, key=lambda w: w[1])) # 같은 일을 한 줄로
print(sorted(workers, key=lambda w: w[1], reverse=True))