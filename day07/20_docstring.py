# 20_docstring.py
# 함수 첫 줄의 """ """ 설명은 help()로 꺼내 보는 함수 설명서

def get_grade(score):
    """
    점수를 받아 위험 등급 문자열을 돌려준다.
    Args:
    score: 0~100 위험 점수
    Returns:
    "위험" / "주의" / "정상"
    """
    if score >= 70:
        return "위험"
    elif score >= 50:
        return "주의"
    return "정상"

help(get_grade) 