import os
import time
import subprocess
import sys
"""""
this is going to be a pain in the ass to remake into python
"""""
TIME = 0
DEFAULTMOVETIME = 0
NAME = "ENDO"


def SHELL():
    os.system('cls' if os.name == 'nt' else 'clear')
    option = input("RSHELL: ")
    if option == "debug":
        os.system('cls' if os.name == 'nt' else 'clear')
        print("DEBUG MODE")
        print("VERSION: 0.2")
        print("ANIMATRONIC NAME =", NAME)
        print("ASSIGNED ANIMATRONIC: no")
        
        hang = input("RSHELL: ")
    if option == "help":
        os.system('cls' if os.name == 'nt' else 'clear')
        print("DEBUG - OPENS DEBUG MENU")
        print("RUNFILE ###.py - RUN A FILE DIRECTLY IN SHELL")
      
        print("START - WILL START NIGHTMODE")
        print("PRESS ENTER TO RETURN TO SHELL")
        hang = input("RSHELL: ")
        SHELL()
    if option == "info":
        process = subprocess.Popen([sys.executable, "info.py"])
        hang = input("RSHELL: ")

    if option == "runfile":
        print("\033[91mWELCOME TO RUNFILE, TYPE THE FILENAME BELOW\033[0m")
        FILED = input(":")
        processA = subprocess.Popen([sys.executable, FILED])
        hang = input("RSHELL: ")

def STAGEMODE():
    print("RETURNING TO STAGE")
    print("ONSTAGE")
    hang = input("END, PRESS ENTER TO RETURN TO SHELL")
    SHELL()


def STARTNIGHTMODE():
    ROOM = 0
    OPERT = 0
    NIGHTTIME = 0
    os.system('cls' if os.name == 'nt' else 'clear')
    print("STARTING NIGHTMODE")
    print("\033[91mNIGHT MODE IS NOW ON\033[0m")
    print("ENDO IS IN ROOM: ", ROOM)
    process = subprocess.Popen([sys.executable, "walksim.py"])

    while True:
        print("\033[91mTIME IS: \033[0m", NIGHTTIME)
        time.sleep(1)
        NIGHTTIME += 1
        if NIGHTTIME == 200:
            print("0 = 0")
            print("clock is 6AM, returning to stage")
            STAGEMODE()
            break


def STARTUP():
    MODE = 0
    print("INIT STARTUP")
    print("--------------------------")
    print("PRESS ENTER TO STARTUP")
    print("ENTER DEBUG AND PRESS ENTER TO ENTER DEBUG MODE ")
    SHELL()
    print("starting")
    os.system('cls' if os.name == 'nt' else 'clear')
    print("S")

    STARTNIGHTMODE()


STARTUP()

