import random
import time
def MOVEMENTOP():
    NIGHTT = True
    RAND = random.randint(1, 20)
    ME = 0

    while NIGHTT == True:
        time.sleep(1)
        ME += 1
        if ME == RAND:
            # MOVE HERE
            print("I HAVE MOVED!")
            ME += 1

MOVEMENTOP()
