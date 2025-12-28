import threading
import time

def boil_egg():
    print(f"boiling eggs")
    time.sleep(3)
    print(f"finish boiling")

def boiling_milk():
    print(f"bpiloing m,ilk")
    time.sleep(4)
    print(f"fininsh")
    
start = time.time()

t1 = threading.Thread(target = boil_egg)
t2 = threading.Thread(target= boiling_milk)

t1.start()
t2.start()
t1.join()
t2.join()

end = time.time()

print(f"breaffast {end - start :.2f} seconds")

