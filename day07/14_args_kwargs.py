# 14_args_kwargs.py
# *args는 개수가 정해지지 않은 위치 인수를 튜플로,
# **kwargs는 키워드 인수를 딕셔너리로 받는다

def greet_workers(*names): # 몇 명이든 튜플로 받는다
    print(type(names), names)
    for n in names:
        print(f"{n}님 안전 점검 시작")

greet_workers("김안전")
greet_workers("이작업", "박관리")

def configure(**options): # 키워드 인수를 딕셔너리로 받는다
    print(type(options))
    for key, value in options.items():
        print(f" {key} = {value}")

configure(threshold=80, sound=True)