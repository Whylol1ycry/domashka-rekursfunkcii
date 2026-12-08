def count_routes(n, blocked):
    if n < 0 or n in blocked:#промахнулись мимо 0 или наступили на закрытую ступень
        return 0
    if n == 0:#дошли до начала (или уже были на 0)
        return 1

    step1 = count_routes(n - 1, blocked)#Считаем маршруты, если последний шаг был на 1 ступень
    step2 = count_routes(n - 2, blocked)#на 2 ступени
    step3 = count_routes(n - 3, blocked)#на 3 ступени

    return step1 + step2 + step3#Складываем все подходящие варианты


print(count_routes(3, []))#Проверка работы функции
print(count_routes(4, [2]))
print(count_routes(3, [1, 2]))
print(count_routes(0, []))
