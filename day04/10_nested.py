# 10_nested.py
# 반복문 안에 반복문을 넣어 "2차원 작업"을 표현. 카메라 N대 x 작업자 M명 매트릭스

cameras = ["CAM01", "CAM02", "CAM03"]
workers = ["김안전", "이작업"]

for cam in cameras:
    for worker in workers:
        print(f"{cam} → {worker}")
        
# 3 × 2 = 6번 실행 (모든 조합)
# break/continue는 가장 안쪽만 영향
# 3단 이상 중첩은 코드 스멜