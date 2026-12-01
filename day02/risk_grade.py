#risk_grade.py
score = int(input("위험점수 (00~100): "))

#등급 (0~19-> 0급 ... 80~100-> 4급)
grade = min(score // 20, 4)

#게이지 (■ 점수의 1/10 만큼)
bar_length = score // 10
bar = "■" * bar_length + "□" * (10 - bar_length)

#결과 출력
print(f"점수 {score}점 / {grade}급 / [{bar}]")