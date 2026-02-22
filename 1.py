while True:
    input_str = input("Введите числа через пробел: ")
    raw_list = input_str.split()
    power_input = input("Введите степень: ")
    if not power_input.lstrip('-').isdigit():
        print("Ошибка: степень должна быть целым числом.")
        continue
    power = int(power_input)
    result_list = []
    for element in raw_list:
        if element.lstrip('-').isdigit():
            res = int(element) ** power
            result_list.append(str(res))
        else:
            result_list.append(element * power)
    print("Вывод:", " ".join(result_list))