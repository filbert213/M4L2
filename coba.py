import schedule, time

def job_with_argument(name):
    print(f"I am {name}")
    print("Aku sudah ngantuk")

schedule.every (10).seconds.do(job_with_argument, name="Ali")

while True:
    schedule.run_pending()
    time.sleep(1)