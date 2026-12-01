#id_information_extractor.py
# 1. CAM ID 한글자씩
camara_id = "CAM03"
print(f"camara_id: {camara_id}")
print(camara_id[0])
print(camara_id[1])
print(camara_id[-1])
print(camara_id[-2])

# 2. 작업자 ID 분석
worker_id = "W2026045"
print(worker_id[0], worker_id[1], worker_id[2], worker_id[3], worker_id[4], worker_id[5], worker_id[6], worker_id[7])

# 3. 이벤트 코드 분해
event_id = "EV2026A0123"
print(event_id[0], event_id[1], event_id[2], event_id[3], event_id[4], event_id[5], event_id[6], event_id[7], event_id[8], event_id[9], event_id[10])