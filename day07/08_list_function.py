# 08_list_function.py
# 리스트를 매개변수로 받으면 오전·오후 어떤 명단이든 같은 함수로 처리한다

def count_over(scores, limit):
    count = 0
    for s in scores:
        if s >= limit:
            count += 1
    return count

def average(scores):
    return sum(scores) / len(scores)

morning = [78, 65, 92, 45]
evening = [55, 81, 73]
print(count_over(morning, 70)) # 2
print(count_over(evening, 70)) # 2
print(f"{average(morning):.1f}") # 70.0