# 26_risk_score_function_chain.py
# 목표: 함수의 결과를 다음 함수의 입력으로 이어 문자열 점수 6건을 처리한다
# 문제 - 문자열 점수를 함수 체인으로 검사·보정·판정하고 등급별로 세어라.

# 출력 예시)
# "" → 오류: 빈 값
# '120' → 100점 위험
# 등급별: {'위험': 2, '정상': 2, '주의': 1}


# 데이터 
raw = ["85", " 42 ", "", "120", "-5", "63"]

# 만들 함수 (앞 함수의 결과가 다음 함수의 입력)
# 1. parse_score(text) → 공백 제거 후 (정수, None), 빈 값이면 (None, "빈 값")
def parse_score(text):
    text = text.strip()

    if not text:
        return None, "빈 값"

    return int(text), None

# 2. normalize(score) → 0 미만은 0, 100 초과는 100
def normalize(score):
    return max(0, min(score, 100))

# 3. to_grade(score) → 70↑ 위험 / 50↑ 주의 / 정상
def to_grade(score):
    if score >= 70:
        return "위험"
    elif score >= 50:
        return "주의"
    else:
        return "정상"

# 4. process(text) → (점수, 등급, 오류) ①~③을 차례로 부른다
def process(text):
    score, error = parse_score(text)
    if error:
        return None, None, error

    score = normalize(score)
    grade = to_grade(score)
    return score, grade, None

# 5. process_all(texts) → 한 건씩 출력하고 {등급: 개수} 반환
def process_all(texts):
    counts = {}

    for text in texts:
        score, grade, error = process(text)

        if error:
            print(f"{text!r} → 오류: {error}")
            continue

        print(f"{text!r} → {score}점 {grade}")
        counts[grade] = counts.get(grade, 0) + 1

    return counts

# 출력
print(f"등급별: {process_all(raw)}")
