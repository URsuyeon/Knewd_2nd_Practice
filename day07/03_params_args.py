# 03_params_args.py
# 매개변수는 정의할 때 받을 자리, 인수는 호출할 때 넘기는 실제 값

def show_score(name, score): # name, score : 매개변수 (받을 자리)
    print(f"{name}: {score}점")

show_score("김안전", 78) # "김안전", 78 : 인수 (넘기는 값)
show_score("이작업", 92)
# show_score("박관리") # 인수가 모자라면 TypeError