import math
from tabulate import tabulate

print("===================================================")
print("====================Калькулятор====================")
print("===================================================")

number1=float(input("Введите первое число:"))
number2=float(input("Введите второе число:"))
print("Для бинарных значений пишите знак, а для унарных номер операции в списке")
act=input("""Введите операцию бинарную операцию (Значиния будут зависеть от обоих чисел):
1. +
2. -
3. *
4. /
5. %
или унарную операцию (Значения будут выводиться для значения числа 1):
1. Корень (Число должно быть строго больше 0!)
2. Число в квадрате
3. Синус угла
4. Косинус угла
5. Факториал числа (Число должно быть неотрицательным!)
""")
if act=="+":
    result=number1+number2
elif act=="-":
    result=number1-number2
elif act=="*":
    result=number1*number2
elif act=="/":
    if number2==0:
        print("Ошибка вычисления")
    else:
        result=number1/number2
elif act=="%":
    result=number1%number2
elif act=="//":
    if number2==0:
        print("Ошибка вычисления")
    else:
        result=number1//number2
elif act=="**":
    result=number1**number2

elif act=="1":
    result=math.sqrt(number1)
elif act=="2":
    result=number1**2
elif act=="3":
    result=math.sin(number1)
elif act=="4":
    result=math.cos(number1)
elif act=="5":
    result=math.factorial(number1)
else:
    print("Неизвестная команда")

print("=============================================")
print("====================",result, "====================")
print("=============================================")