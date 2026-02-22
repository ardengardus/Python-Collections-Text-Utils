print("Программа подсчета слов:")
while True:
    text = input("\nВведите строку: ")
    words_list = text.lower().split()
    unique_words = set(words_list)
    print()
    for word in unique_words:
        count = words_list.count(word)
        print(f"{word}: {count}")