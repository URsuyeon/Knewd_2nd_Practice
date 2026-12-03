# 11_camera_worker_matrix.py
# 목표: 중첩 반복문으로 카메라·작업자·시간대 매트릭스를 출력한다

cameras = ["CAM01", "CAM02", "CAM03"]
workers = ["김안전", "이작업", "박관리", "정안전"]
total = 0
# 1. 카메라 3대 x 작업자 4명을 중첩 for로 출력
# 2. 출력할 때마다 total을 1씩 늘리기
for cam in cameras:
    for worker in workers:
        print(f"[{cam}] → {worker}")
        total += 1

print(f"총 {total}건 ({len(cameras)} x {len(workers)})\n")

# 3. 9시 - 11시 X 카메라 점검표를 한 줄씩 출력 예시) "09시 | CAM01 ✓ CAM02 ✓ CAM03 ✓"
for hour in range(9, 12):
    print(f"{hour:02d}시 | ", end="")
    for cam in cameras:
        print(f"{cam} ✓ ", end="")
    print()
