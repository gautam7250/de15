import threading, time
from collections import Counter
from pathlib import Path

log = Path(__file__).parent / "app.log"
log.write_text("")                       # start with an empty log

lines = ["INFO login ok", "ERROR db timeout", "WARN memory high",
         "garbage", "INFO job done", "ERROR payment failed"]

def produce():                           # pretend to be an application
    with log.open("a") as f:
        for line in lines:
            f.write(line + "\n")
            f.flush()                    # write immediately
            time.sleep(0.5)

producer = threading.Thread(target=produce)
producer.start()                         # runs alongside the reader

counts, bad = Counter(), 0               # Counter counts each level
with log.open() as f:
    while True:
        finished = not producer.is_alive()   # has the writer stopped?
        line = f.readline()                  # read the next new line
        if line:
            level = line.split()[0]          # first word
            if level in ("INFO", "WARN", "ERROR"):
                counts[level] += 1
                if level == "ERROR":
                    print("ALERT:", line.strip())
            else:
                bad += 1                     # unreadable line
        elif finished:
            break                            # nothing left to read
        else:
            time.sleep(0.1)                  # wait for more

print(dict(counts), "bad:", bad)
