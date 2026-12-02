# 07_error_fix.py
# 에러 3개를 하나씩 고친다

'''
if score >= 70
    print("위험 점수") # → SyntaxError: expected ':'

if score >= 50:
print("주의 점수") # → IndentationError: expected an indented 

if score = 85:
    print("85점") # → SyntaxError: ... Maybe you meant '=='

'''
score = 85
if score >= 70:
    print("위험 점수")

if score >= 50:
    print("주의 점수")

if score == 85:
    print("85점")

