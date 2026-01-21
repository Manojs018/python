from threading import *
from time import *

def display(str1):
    l.acquire()
    for x in str1:
        print(x)
        sleep(1)
    l.release()

l = Semaphore(2)

t1 = Thread(target = display, args = ('HELLO WORLD',))
t2 = Thread(target = display, args = ('WELCOME',))

t1.start()
t2.start()
t1.join()
t2.join()