import tomllib
import subprocess
import threading
import math
from datetime import datetime, timedelta
import time


def read_config():
    with open("config.toml", "rb") as f:
        config = tomllib.load(f)
    return config["alarms"]


def next_fire_time(start_time, frequency_seconds):
    now = datetime.now()
    elapsed = (now - start_time).total_seconds()
    if elapsed < 0:
        return start_time
    n = math.ceil(elapsed / frequency_seconds)
    return start_time + timedelta(seconds=n * frequency_seconds)


def run_alarm(title, alarm_time, frequency=None):
    start = datetime.strptime(alarm_time, "%Y-%m-%d %H:%M")
    if frequency:
        while True:
            fire_at = next_fire_time(start, frequency)
            sleep_seconds = (fire_at - datetime.now()).total_seconds()
            if sleep_seconds > 0:
                time.sleep(sleep_seconds)
            subprocess.run(["notify-send", title, "Alarm fired!"])
    else:
        sleep_seconds = (start - datetime.now()).total_seconds()
        if sleep_seconds > 0:
            time.sleep(sleep_seconds)
        subprocess.run(["notify-send", title, "Alarm fired!"])


def main():
    alarms = read_config()
    threads = []
    for alarm in alarms:
        t = threading.Thread(target=run_alarm, args=(alarm["title"], alarm["time"], alarm.get("frequency")))
        t.start()
        threads.append(t)
    for t in threads:
        t.join()


if __name__ == "__main__":
    main()
