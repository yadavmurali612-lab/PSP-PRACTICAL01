# # 1.BASIC CALCULATOR
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
if b != 0:
    print("Division:", a / b)
else:
    print("Division is not possible")


# # 2.GRADE CLASSIFIER
marks = int(input("Enter marks: "))

if marks >= 90 and marks <= 100:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
elif marks >= 60:
    print("Grade D")
elif marks >= 0:
    print("Fail")
else:
    print("Invalid marks")


# # 3.EVEN OR ODD CHECKER
n = int(input("Enter a number: "))
if n % 2 == 0:
    print("Even number")
else:
    print("Odd number")


# # 4.MULTIPLICATION TABLE
n = int(input("Enter a number: "))
for i in range(1, 11):
    print(n, "x", i, "=", n * i)


# # 5.SUM OF N NUTURAL NUMBERS
n = int(input("Enter N: "))
total = 0
for i in range(1, n + 1):
    total = total + i
print("Sum =", total)

# 6.PROGRAM TRACING
n = int(input("Enter a number: "))
sum = 0

for i in range(1, n + 1):
    sum = sum + i

print("Sum =", sum)