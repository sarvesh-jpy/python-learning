import threading
import time

def prepare_chai(type_,wait_time):
    print(f"{type_} chai:breawing")
    time.sleep(wait_time)
    print(f"{type_} chai:finish")


t1 = threading.Thread(target = prepare_chai, args = ("ginger",3 ))
t2 = threading.Thread(target = prepare_chai, args = ("masala",5 ))

t1.start()
t2.start()
t1.join()
t2.join()
print("all chai served")


