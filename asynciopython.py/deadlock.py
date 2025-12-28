import threading

lock_a = threading.Lock()
lock_b = threading.Lock()


def task1():
    with lock_a:
        print ("task 1")
        with lock_b:
          print ("task2")

def tasks2():
    with lock_b:
        print ("task 3")
        with lock_a:
          print ("task2")

t1 = threading.Thread(target=task1)
t2 = threading.Thread(target=tasks2)

t1.start()
t2.start()
