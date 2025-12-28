# FIX 1: Import 'Process' (Capital P)
from multiprocessing import Process  
import time

def crunch_numbers():
    print(f"Started the count...")
    count = 0
    # A heavy CPU task (counting to 10 million)
    for _ in range(10000000):
        count += 1
    print(f"Finished the count!")

if __name__ == "__main__":
    start_time = time.time()

    # FIX 2: Use 'Process' here too
    process1 = Process(target=crunch_numbers)
    process2 = Process(target=crunch_numbers)

    process1.start()
    process2.start()

    process1.join()
    process2.join()

    end_time = time.time()
    print(f"Total time taken: {end_time - start_time:.2f} seconds")