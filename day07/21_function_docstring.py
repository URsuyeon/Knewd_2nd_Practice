# 21_function_docstring.py
# 목표: 함수에 docstring을 달고 help()로 확인한다

# 1. is_dangerous(score)에 한 줄 docstring
def is_dangerous(score):
    """점수를 받아 위험 등급인지 판정한다."""
    return score >= 70

# 2. calc_team_stats(scores)에 Args / Returns가 있는 여러 줄 docstring
def calc_team_stats(scores):
    """
    점수 리스트를 받아 팀 통계를 계산한다.

    Args:
        scores (list): 점수 리스트

    Returns:
        tuple: (평균, 최고)
    """
    return sum(scores) / len(scores), max(scores)


# 3. help(is_dangerous)와 calc_team_stats.__doc__으로 출력
help(is_dangerous)
print(calc_team_stats.__doc__)