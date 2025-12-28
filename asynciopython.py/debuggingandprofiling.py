import threading

chai_stock = 0


def restock():
    global chai_stock
    for _ in range(34342423):
        chai_stock += 1

threads = [threading.Thread(target=restock) for _ in range(2)]

for t in threads: t.start()
for t in threads: t.join()

print(f"chai isaidnioas:", chai_stock)