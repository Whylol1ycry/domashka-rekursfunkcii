def count_digit(number, digit):#создаем функцию для подсчета цифр
    if number < 10:#если осталась одна цифра (или сразу передали 0)
        if number == digit:#проверяем, та ли это цифра
            return 1#нашли совпадение, возвращаем 1
        else:
            return 0#не совпала, возвращаем 0

    last_digit = number % 10#берем последнюю цифру (остаток от деления на 10)
    rest_number = number // 10#убираем последнюю цифру (делим нацело на 10)

    if last_digit == digit:#если последняя цифра подошла
        return 1 + count_digit(rest_number, digit)#прибавляем 1 и проверяем дальше
    else:#если не подошла
        return count_digit(rest_number, digit)#просто проверяем остаток числа


#проверяем на примерах из условия
print(count_digit(707170, 7))
print(count_digit(12121, 1))
print(count_digit(0, 0))
print(count_digit(1234, 9))
