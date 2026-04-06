
#script5

import datetime

def log_event(event):
    time_now = datetime.datetime.now()
    with open("log.txt", "a") as f:
        f.write(f"{time_now} - {event}\n")
    print(f"Logged: {event}")

log_event("system started")
log_event("sensor connected")
log_event("motion detected")