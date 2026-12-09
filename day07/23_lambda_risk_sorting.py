# 23_lambda_risk_sorting.py
# 목표: lambda를 sorted의 key로 써서 작업자를 여러 기준으로 정렬한다

workers = [("김안전", 78, "A팀"), ("이작업", 92, "B팀"),
           ("박관리", 65, "A팀"), ("정안전", 85, "B팀")]

# 1. (이름, 점수, 팀) 4명을 점수 높은 순으로 정렬
by_score = sorted(workers, key=lambda w: w[1], reverse=True)
print(f"점수순: {[w[0] for w in by_score]}\n")


# 2. 이름순으로 정렬
by_name = sorted(workers, key=lambda w: w[0])
print(f"이름순: {[w[0] for w in by_name]}\n")

# 3. 점수순 맨 앞 사람을 "최우선 점검: 이작업 (92점, B팀)"으로 출력
name, score, team = by_score[0]
print(f"최우선 점검: {name} ({score}점, {team})")
