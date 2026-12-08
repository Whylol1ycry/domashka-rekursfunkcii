def count_numbers(data):
    if len(data) == 0:#Базовый случай: если список пустой, возвращаем 0
        return 0

    first = data[0]#Берём первый элемент списка
    rest = data[1:]#Берём остаток списка без первого элемента

    if type(first) == list:#Если первый элемент — список, считаем числа в нём и в остатке
        return count_numbers(first) + count_numbers(rest)
    elif type(first) == int:#Если первый элемент — число, прибавляем 1 и идём дальше по остатку
        return 1 + count_numbers(rest)
    else:#Если попалось что-то другое, просто пропускаем
        return count_numbers(rest)


print(count_numbers([2, [5, 7], [], [9, [1, 3]]]))#Проверка работы функции
print(count_numbers([]))
print(count_numbers([[], [[]]]))
print(count_numbers([1, [2, [3]], 4]))
