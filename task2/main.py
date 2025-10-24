# Ввод списка чисел 
string = input("Введите числа через пробел: ")
numbers = [float(x) for x in string.split()]

# спискок квадратов
squares = [x**2 for x in numbers]

# Вывод результатов
print("Квадраты чисел:", squares)