# 08_dict_list.py
# 딕셔너리 한 개가 이벤트 한 건, 그 딕셔너리를 리스트에 모으면 이벤트 기록이 된다

events = [
{"time": "09:05", "zone": "A구역", "type": "정상"},
{"time": "09:15", "zone": "B구역", "type": "위험구역침범"},
{"time": "09:30", "zone": "A구역", "type": "PPE미착용"},
]

print(events[1]["type"]) # 위험구역침범 : [번호][키]

for e in events:
    print(e["time"], e["zone"], e["type"])
    
events.append({"time": "09:45", "zone": "C구역", "type": "정상"})
print(len(events)) # 4