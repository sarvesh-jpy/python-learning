import threading
import time

def monitor_chai():
    while True:
        print(f"monitoring tea temperature")
        time.sleep(5)

t = threading.Thread(target= monitor_chai , daemon=True)
t.start()

print("main porgeam")