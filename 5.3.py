file = open("tekst.txt",'a',encoding='utf-8')
file.close()
print("Добро пожаловать в Задачник")
while True:

    print()
    print(' Чтобы просмотреть все задачи, нажмите [1]\n Чтобы добавить задачу, нажмите [2]')
    print(' Чтобы удалить задачу, нажмите [3]\n Чтобы завершить работу, нажмите [0]')
    choise = int(input('Введите команду:'))

    if choise == 0:
        break
    elif choise == 1:
        with open("tekst.txt", 'r', encoding='utf-8') as file:
            for index,task in enumerate(file):

                print(f"{index+1}: {task}", end='')

    elif choise == 2:
        with open("tekst.txt", 'a', encoding='utf-8') as file:
            file.write(input()+"\n")

            print('Задача добавлена в список')

    elif choise == 3:
        with open("tekst.txt", 'r', encoding='utf-8') as file:
            for index,task in enumerate(file):

                print(f"{index+1}: {task}", end='')

            lines = file.readlines()
            print()

        delete = int(input('Какую задачу вы хотите удалить?'))-1

        with open('tekst.txt','r', encoding='utf-8') as file:
            lines = file.readlines()
        del lines[delete]

        with open("tekst.txt", 'w', encoding='utf-8') as file:
            file.writelines(lines)
        print('Задача удалена')









