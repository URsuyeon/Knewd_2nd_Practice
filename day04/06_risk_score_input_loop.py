# 06_risk_score_input_loop.py
# 목표: while True + break로 사용자 입력을 받다가 종료 명령에서 빠져나간다

exit_cmds = ["q", "quit", "종료"]
total = 0

while True:
    cmd = input("위험 점수 입력 (q로 종료): ").strip().lower()
    if cmd in exit_cmds:
        print("종료")
        break
    elif not cmd:              # 빈 입력은 무시하고 다시 묻기
        continue
    total += int(cmd)
    print(f"입력 {cmd}점, 누적 {total}점")

print(f"최종 누적 {total}점")