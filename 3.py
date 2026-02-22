print("Программа поиска общих элементов: ")
while True:
    input1 = input("\nВведите первый список: ")
    input2 = input("Введите второй список: ")
    set1 = set(input1.split())
    set2 = set(input2.split())
    common_elements = set1 & set2
    print("Общие элементы:", " ".join(common_elements))