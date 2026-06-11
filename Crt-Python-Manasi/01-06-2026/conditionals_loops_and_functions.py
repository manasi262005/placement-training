# ============================================================
# Profit and Loss Checker
# ============================================================
def checker(cp, sp):
    if cp > sp:
        return "Loss of " + str(cp - sp)
    elif cp < sp:
        return "Profit of " + str(sp - cp)
    else:
        return "No Profit No Loss"

print(checker(1000, 2000))


# ============================================================
# Seven Checker
# ============================================================
def SevenChecker(a, b, c):
    if a == 7:
        return (b * c)
    elif b == 7:
        return (c)
    elif c == 7:
        return ("-1")
    else:
        return (a * b * c)

a = int(input("enter the value of A : "))
b = int(input("enter the value of b : "))
c = int(input("enter the value of c : "))
result = SevenChecker(a, b, c)
print(result)


# ============================================================
# FizzBuzz
# ============================================================
a = int(input("Enter the value of A: "))

if a % 3 == 0 and a % 5 == 0:
    print("Fizz,Buzz")
elif a % 3 == 0:
    print("fizz")
elif a % 5 == 0:
    print("buzz")
else:
    print(a)


# ============================================================
# Phone Bill Calculator
# ============================================================
calls = int(input("enter number of calls: "))
bill = 0
base = 100
if calls < 200:
    print(base)
elif calls >= 200 and calls < 500:
    remain = calls - 200
    bill = remain + base
    print(f"bill is {bill}")
else:
    remain = calls - 200
    bill = 2 * remain + base
    print(f"bill is {bill}")


# ============================================================
# Delivery Bill Calculator
# ============================================================
veg_base = 120
bill = 0
distance = int(input("enter the distance: "))
if distance < 3:
    print(f"Bill is : {veg_base}")
elif distance > 3 and distance < 6:
    bill = (distance - 3) * 3 + veg_base
    print(f"bill is {bill}")
else:
    bill = 3 * 3 + (distance - 6) * 6 + veg_base
    print(f"bill is {bill}")


# ============================================================
# Weirdness Check (If-Else)
# ============================================================
n = int(input("enter a number : "))
if n % 2 == 0 and n >= 2 and n <= 5:
    print("Not Weird")
elif n % 2 == 0 and n >= 6 and n <= 20:
    print("weird")
elif n % 2 == 0 and n > 20:
    print("not weird")
else:
    print("weird")


# ============================================================
# BMI Calculator
# ============================================================
weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))
bmi = weight / (height ** 2)
print(f"Your BMI is: {bmi:.2f}")

if bmi < 18.5:
    print("underweight")
else:
    if 18.5 >= bmi < 24.5:
        print("normal")
    elif 24.5 >= bmi < 30:
        print("overweight")
    else:
        print("obesity")


# ============================================================
# Print Squares Using For Loop
# ============================================================
n = int(input("Enter a number: "))
for i in range(0, n):
    print(i ** 2)


# ============================================================
# While Loop — Skip Multiples of 3
# ============================================================
i = 1
while True:
    if i % 3 == 0:
        continue
    print(i)
    i += 1


# ============================================================
# Triangle Type Checker (Equal / Isosceles / Scalene)
# ============================================================
a = int(input("enter the value of A : "))
b = int(input("enter the value of b : "))
c = int(input("enter the value of c : "))

if a == b and b == c and a == c:
    print("equal")
elif a == b or b == c or a == c:
    print("isosceles")
else:
    print("every thing is different")


# ============================================================
# Triangle Validity Check
# ============================================================
a, b, c = 10, 10, 12
if a >= b + c and b >= a + c and c >= b + c:
    print("triangle")
else:
    print("not triangle")
