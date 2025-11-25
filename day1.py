#day1 basic print
def task_study():
    city="Tokyo"
    gpa=2.5
    study_days=90
    total_minutes=study_days*1440
    print("I want to go",city,"my gpa is",gpa)
    print(f"I want to go {city} after {study_days} ({total_minutes:.1f} mins)")

def task_basic():
    age=20
    print(30+5)
    print("MIKE")
    print(age)
if __name__ == "__main__":
    # 在同一任务窗里运行：调用你想复习的任务

    task_basic()

# ...existing code...