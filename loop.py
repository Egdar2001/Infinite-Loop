import time
import random

def get_current_time():
    print("Attempting to succeed...")
    return random.choice([time.ctime()])

def keep_going():
    print("Not there yet, keep pushing...")

success = False
tried = True
while not success:
    if not success and tried:
        keep_going()
        time.sleep(1)
print("Success achieved")  