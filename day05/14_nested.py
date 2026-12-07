# 14_nested.py
# 리스트 안에 리스트를 넣어 행과 열이 있는 표 형태 데이터를 만든다

# 카메라 × 시간대 점수
camera_scores = [
[15, 22, 18, 35, 78], # CAM01
[10, 15, 12, 28, 65], # CAM02
[20, 30, 25, 45, 88], # CAM03
]

# 두 단계 인덱싱
print(camera_scores[0]) # CAM01 전체
print(camera_scores[0][0]) # 15
print(camera_scores[1][3]) # 28