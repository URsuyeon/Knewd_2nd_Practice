# 09_invalid_data_skip.py
# 목표: continue로 무효한 데이터를 건너뛰면서 유효 데이터만 처리한다

logs = ["09:00 정상", "", "09:15 위험", "   ", "09:30 정상"]
# 1. 로그 중 빈줄(공백만 있는 줄 포함)은 건너뛰고 나머지만 "처리: O" 출력
for l in logs:
    if not l.strip():
        continue
    print(f"처리: {l}")
print()

# 2. 설정 줄 중 #으로 시작하는 주석줄은 건너뛰고 "설정: O" 출력
config_lines = ["# 카메라 설정", "CAM01=ON", "# 끈 카메라", "CAM02=OFF"]
for c in config_lines:
    if c[0] == "#":
        continue
    print(f"설정: {c}")
print()

# 3. 점수 중 0~100 밖의 값은 건너뛰고 "유효 점수 O" 출력
scores = [78, -1, 92, 150, 45]
for s in scores:
    if s < 0 or s > 100:
        continue
    print(f"유효 점수: {s}")