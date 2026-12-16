import random
n = int(input("Enter no. of iterations: "))
sum = 0
for i in range(n):
    num = 100000
    in_circle = 0
    for i in range(num):
        x = random.random()
        y = random.random()
        if x**2 + y**2 < 1:
            in_circle += 1
    sum += 4 * in_circle / num
print("The value of pi = " + str(sum / n))