import math

# https://www.inf.fu-berlin.de/lehre/WS01/19548-U/shannon.html

print("SHANNON HARTLEY THEOREM")
print("ACHIEVABLE CAPACITY CALCULATION")
print("C = B * log2(1 + S/N)")
print("------------------------------------------")

b = float(input("Enter bandwidth\n"))
s = float(input("Enter average signal power\n"))
n = float(input("Enter average noise power\n"))

if b < 0 or s < 0 or n <= 0:
    print("Bandwidth and signal power must not be negative, and noise power must be positive")
else:
    c = b * math.log2(1 + s / n)
    print("The achievable channel capacity is %.2f bits/sec" % c)
