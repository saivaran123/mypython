total_balls = int(input())
total_runs = int(input())
chennai_runs = int(input())
chennai_balls = int(input())
overs = total_balls // 6
current_run_rate = chennai_runs / (chennai_balls / 6)
total_run_rate = total_runs / overs
COMPLETED_OVERS = chennai_balls//6
print(overs)
print(total_run_rate)
print(current_run_rate)
print(COMPLETED_OVERS)
print("Eligible to Win" if current_run_rate > total_run_rate else "Not Eligible to Win")
