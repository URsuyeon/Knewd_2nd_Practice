# 15_camera_time_score_matrix.py
# 목표: 카메라 3대의 시간대 점수를 중첩 리스트로 다루고 통계를 만든다

scores = [[15, 22, 18, 35, 78],   # CAM01
          [10, 15, 12, 28, 65],   # CAM02
          [20, 30, 25, 45, 88]]   # CAM03

cams = ["CAM01", "CAM02", "CAM03"]
hours = ["09시", "10시", "11시", "12시", "13시"]

# 1. 카메라 3대 × 시간 5칸 점수표를 표 형식으로 출력

header = f"{'CAM|hours':<8}"
for h in hours:
    header += f"{h:>5}"
print(header)

for i in range(len(scores)):
    line = f"{cams[i]:<8}"
    for v in scores[i]:
        line += f"{v:>6}"
    print(line)
    
print()

# 2. 카메라별 평균: 한 줄(행)을 꺼내 평균, 소수점 첫째 자리
for i in range(len(scores)):
    row = scores[i]
    print(f"{cams[i]}: 평균 {sum(row) / len(row):.1f}")

print()

# 3. 시간대별 합계: 같은 칸(열)을 카메라마다 더한다
for j in range(len(hours)):
    total = 0
    for i in range(len(scores)):
        total += scores[i][j]
    print(f"{hours[j]} 합계 {total}")
print()

# 4. 카메라 별 합계: 같은 칸(행)을 시간대마다 더한다
for i in range(len(scores)):
    total = 0
    for j in range(len(hours)):
        total += scores[i][j]
    print(f"{cams[i]} 합계 {total}")
