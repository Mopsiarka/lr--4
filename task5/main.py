# Исходный список чисел
string = input("Введите числа")
numbers = [float(x) for x in string.split()]

count = 0  # Счетчик чисел больше 10

# Подсчет 
for num in numbers:
    if num > 10:
        count += 1
#Вывод
print(f"Количество чисел больше 10: {count}")