import threading
import time

def take_order():
    for i in range(1, 3):
        print(f"Taking order {i}")
        time.sleep(5)

def brew_chai():
    for i in range(1, 3):
        # Improved the text here so you can tell the difference in the output!
        print(f"Brewing Chai {i}") 
        time.sleep(2)

# --- THE FIX IS HERE ---
# Remove the extra () in the middle
take_thread = threading.Thread(target=take_order) 
brew_thread = threading.Thread(target=brew_chai)

# 1. Start the workers
take_thread.start()
brew_thread.start()

# 2. Main program waits for them to finish
take_thread.join()
brew_thread.join()

# 3. This runs ONLY after both threads are done
print("All orders taken and chai brewed")