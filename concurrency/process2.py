from multiprocessing import Process

import time

def cpu_heavy():
    print(f"crunching some numbers")
    total = 0
    for i in range(10**9):
        total += i
    print("done")

if __name__ == "__main__":
    start = time.time()
    process = [Process(target=cpu_heavy) for _ in range(2)]

    [t.start() for t in process]
    [t.join() for t in process]

    print(f"time taken{time.time() - start:.2f} seconds")