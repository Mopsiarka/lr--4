# Исходный список вещественных чисел
input_string = input("Введите вещественные числа  ")
numbers = [float(x) for x in input_string.split()]

# Генератор списка для получения целой части
integer_parts = [int(num) for num in numbers]

#Вывод
print("Целые части:", integer_parts)