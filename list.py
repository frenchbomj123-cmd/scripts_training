
COMPLETE = "Выполнено"
NOT_COMPLETE = "Не выполнено"

todo_list = [
    ["Проснуться",NOT_COMPLETE],
    ["Воркать",NOT_COMPLETE],
    ["Похавать",NOT_COMPLETE],
    ["Жить",NOT_COMPLETE],
]

while 1:
    print("Варианты действий:\n1 - Добавить\n2 - Удалить\n3 - Выполнить\n4 - Сортировать\n5 - Показать всё")
    
    command = int(input("Что сделать: "))
    
    if command == 1:
        new_task = input("Добавить новую задачу: ")
        todo_list.append([new_task,NOT_COMPLETE]) 
        
    elif command == 2:
        delete_task_index = int(input("Удалить задачу под номером: "))
        del todo_list[delete_task_index - 1]
        
    elif command == 3:
        complete_task_index = int(input("Выполнить задачу под номером: "))
        todo_list[complete_task_index - 1][1] = COMPLETE
        
    elif command == 4:
        todo_list.sort()
        print("Список отсортирован")
    
    elif command == 5:
        print("Список задач:")
    
        for i in range(len(todo_list)):
            print(f"{i+1}) {todo_list[i][0]}, Состояние - {todo_list[i][1]}")
    
    else:
        print("Не верная команда")
    