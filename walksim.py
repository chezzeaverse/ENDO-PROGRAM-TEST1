import random
import time
from playsound3 import playsound
def MOVEMENTOP():
    NIGHTT = True
    RAND = random.randint(1, 5)
    ME = 0
    ROOMNUMB = 1
    while NIGHTT == True:
        time.sleep(1)
        ME += 1
        if ME == RAND:
            # MOVE HERE
            print("I HAVE MOVED!. MOVED TO ROOM= ", ROOMNUMB)
            if ROOMNUMB == 7:
                gobackaroom = random.randint(1, 3)
                print("RETURN")
                ROOMNUMB -= gobackaroom

            else:
                ROOMNUMB += 1
            ME += 1
            playsound('BOOP.wav')
            NIGHTT == False
            time.sleep(1)
            ME = 0
            NIGHTT == True

MOVEMENTOP()
