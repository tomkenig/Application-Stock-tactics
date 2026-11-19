# Stock tactics v0.02dev
# DONE: todo: v0.02dev: add sleep parameters to global config file. Aadd also 23 hours
# DONE: todo: v0.02dev: smth. goes wrong - Process are not automaticly closed after new start
# DONE: todo: v0.02dev: will be exist. DELETE THIS GENERATOR - not needed
import time
from datetime import datetime, timedelta
import measures_and_dimensions as md


if __name__ == "__main__":
    app_conf = md.get_settings_json()

    print(app_conf["worker_tactics_generator_work_hours"])
    print(app_conf["worker_tactics_generator_sleep"])

    end_date = datetime.strptime(str(datetime.now() + timedelta(hours=app_conf["worker_tactics_generator_work_hours"]))[0:16], "%Y-%m-%d %H:%M")
    print("start worker")
    while datetime.strptime(str(datetime.now())[0:16], "%Y-%m-%d %H:%M") < end_date:
        print("You can cancel in 5 seconds")
        time.sleep(5)
        try:
            exec(open("tactic_generator.py").read())
        except:
            time.sleep(app_conf["worker_tactics_generator_sleep"])
            print("waiting...")
            continue
