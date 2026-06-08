import tomllib
import subprocess
import threading
from datetime import datetime
import time


def read_config():
    with open("config.toml", "rb") as f:
        config = tomllib.load(f)
    return config["alarms"]


def run_alarm(title, alarm_time, interval=None):
    target = datetime.strptime(alarm_time, "%Y-%m-%d %H:%M")
    sleep_seconds = (target - datetime.now()).total_seconds()
    if sleep_seconds > 0:
        time.sleep(sleep_seconds)
    subprocess.run(["notify-send", title, "Alarm fired!"])
    if interval:
        while True:
            time.sleep(interval)
            subprocess.run(["notify-send", title, "Alarm fired!"])


def main():
    alarms = read_config()
    threads = []
    for alarm in alarms:
        t = threading.Thread(target=run_alarm, args=(alarm["title"], alarm["time"], alarm.get("interval")))
        t.start()
        threads.append(t)
    for t in threads:
        t.join()


if __name__ == "__main__":
    main()
