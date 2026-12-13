import random
import time
from playsound import playsound
def MOVEMENTOP():
    NIGHTT = True
    RAND = random.randint(1, 20)
    ME = 0
    while NIGHTT == True:
        time.sleep(1)
        ME += 1
        print("RAND= ", RAND)
        print("ME= ", ME)
        if ME == RAND:
            # MOVE HERE
            print("I HAVE MOVED!")
            ME += 1
            playsound('BOOP.wav')
            NIGHTT == False
            time.sleep(1)
            ME = 0
            NIGHTT == True

MOVEMENTOP()
