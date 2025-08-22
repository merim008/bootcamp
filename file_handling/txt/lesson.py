# file = open ("test.txt",'w+',encoding='utf-8')
# file.write('  Jorobaeva  Aimeerim    2008-jyly   28-07    jalal-Abad    oblastyna karashtuu  Ala-bukada  tuulgan')
# file.close()


# with open('test.txt','w+',encoding='utf-8') as file1:
#     file1.write(' Jorobaeva  Aimeerim    2008-jyly   28-07    jalal-Abad    oblastyna karashtuu  Ala-bukada  tuulgan  ')
#
# with open('test.txt', 'r', encoding='utf-8') as file:
#     print(file.read()



# print(file.read())
# print(file.readline())
# print(file.readlines())


                            # 23   07   2025
"""
    'r' (read) okuu -> открывает фaйл для чтения. (по умолчанию)
    'w' (write) jazuu -> открывает файл нa запись. Если файла нет, то будет создан новый.
            Eсли файл сушествует, данные в нем будут перезаписаны.
    'x' -> открывает файл на запись. Если файл уже существует, операция будет ошибкой.
    'a' (append) koshuu-> открывает файл и дозаписывает в него данные, не стирая предыдущие.
           Создает новый файл, если он не существует.
    '+' -> Позволяет работать с файлом как для записи так и для чтения
"""

# file = open('test.txt', 'r', encoding='utf-8')
# # file.write('Hello Kubochka ya selfi')
# print(file.read())
# file.close()
#
# file_write = open('test.txt', '', encoding='utf-8')
# file_write.write('\nHello tuple')
# print(file_write.read())
# file_write.close()
#
# with open('help.txt', 'w', encoding='utf-8') as file1:
#     file1.write('Jorobaeva Aimeerim   2008-jyl  28-iul     Jalal-Abad     Ala-Buka    Padek    aiylynda tuulgan\n  2016-jyly T.Jorobaev atyndagy 9-mektepke  bargan\n 2024-jyly  9-klassty ayaktagan\n  Azyrky uchurda    Navis.academiada 2-aiynda  okuit')








import json
with open('data.json', 'r', encoding='utf-8') as file:
    data = json.load(file)
for key, value in data.items():
    print(f"{key}: {value}")


#
#
# with open('help.txt', 'r', encoding='utf-8') as file:
#     print(file.read())



# print(file.read())
# print(file.readline())
# print(file.readlines())