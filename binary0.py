#This program illustrates one way binary search can be done
#At this point arrays haven't been covered.
#A random number is selected from 1 to s.
#We then compute the midpoint
#If the midpoint is less than x, we update the value of low
#If midpoint is greater than x, we update the value of high
#Search is repeated until the number is found
#Also, we change the value of s to illustrate this happens in O(log n) time

from random import randint as rint

pow = 2
s = 10**pow
x = rint(1,s)
lo = 1
hi = s
guesses = 0
print(f"The computer chose {x}.")
while lo <= hi:
    mid = (lo + hi)//2
    if mid == x:
        print("Found")
        break
    elif mid < x:
        lo = mid + 1
    else:
        hi = mid - 1
    guesses += 1
    print(f"Low: {lo}, Mid: {mid}, Hi: {hi}, Guesses: {guesses}")
