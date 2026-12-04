import datetime
from data import log_history

def calc(items):
    s = 0
    for i in items:
        s = s + i["price"] * i["qty"]
    return s

def check_and_log(msg):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{now}] LOG: {msg}"
    print(entry)
    log_history.append(entry)

def fmt_money(val):
    return f"{round(val, 2)} руб."
