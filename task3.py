#1
minutes = int(input(">>>"))
hours = minutes // 60
remaining_minutes = minutes % 60
print(">>>", hours)
print(">>>", remaining_minutes)

#2
A = int(input())
B = int(input())
H = int(input())
if H < A:
    print("Недосып")
elif H > B:
    print("Пересып")
else:
    print("Это нормально")        

#3
a = float(input())
b = float(input())
c = float(input())
p = (a + b + c) / 2
area = (p * (p - a ) * (p - b) * (p - c)) ** 0,5

#4
import math
figure_type = input()
if figure_type == "треугольник":
    a = float(input())
    b = float(input())
    c = float(input())
    p = (a + b + c) / 2
    area = math.sqrt(p * (p-a) * (p - b) * (p - c))
    print(area)
elif figure_type == "прямоуольник":
    a = float(input())
    b = float(input())
    area = a * b 
    print(area)
elif figure_type == "круг":
    r = float(input())
    area = 3,14 * r ** 2
    print(area) 

#5       
n = int(input("> "))
if n % 10 == 1 and n % 100 != 11:
    print(f"{n} программиста")
elif 2 <= n % 10 <= 4 and (n % 100 < 10 or n % 100 >= 20):
    print(f"{n} программиста")
else:
    print(f"{n} программиста")

#6
ticket = input(">>>")
if len(ticket) == 6:
    first_half = ticket[:3]
    second_half = ticket[3:]
    sum1 = sum(int(digit) for digit in first_half)
    sum2 = sum(int(digit) for digit in second_half)
    if sum1 == sum2:
        print(">>> Счастливый")
    else:
        print(">>> Несчастливый")
else:
    print("Неверный номер билета")  
