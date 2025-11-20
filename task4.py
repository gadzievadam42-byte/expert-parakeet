#1.1
num = int(input("Введите целое число: "))
if num < 0:
    result = abs(num)
elif num == 0:
    result = 1
else:
    result = num
print(result)        
#2.1
text = input("Введите строку: ")
has_dot = "." in text
print(has_dot)
#3.1
num1 = int(input("Введите первое число: "))
num2 = int(input("Введите второе число: "))
divisible1 = num1 % 3 == 0
divisible2 = num2 % 3 == 0
if divisible1 and divisible2:
    print(True)
elif divisible1 or divisible2:
    print("Одно число делится на 3")
else:
    print(False)    
