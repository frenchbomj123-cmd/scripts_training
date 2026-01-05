
COMPLETE = "Выполнено"
NOT_COMPLETE = "Не выполнено"

todo_list = [
    ["Проснуться",NOT_COMPLETE],
    ["Воркать",NOT_COMPLETE],
    ["Похавать",NOT_COMPLETE],
    ["Жить",NOT_COMPLETE],
]

def add_task(todo_list :list, new_task: str) -> None:
    todo_list.append([new_task,NOT_COMPLETE]) 

def remove_task(index: int) -> None:
    del todo_list[delete_task_index ]

def complete_task(index : int) -> None:
    todo_list[complete_task_index - 1][1] = COMPLETE

def sort_todo_list() -> None:
    todo_list.sort()
    print("Список отсортирован")

def print_todo_list() -> None:
    print("Список задач:")

    for i in range(len(todo_list)):
        print(f"{i+1}) {todo_list[i][0]}, Состояние - {todo_list[i][1]}")


while 1:
    print("Варианты действий:\n1 - Добавить\n2 - Удалить\n3 - Выполнить\n4 - Сортировать\n5 - Показать всё")
    
    command = int(input("Что сделать: "))
    
    if command == 1:
        new_task = input("Добавить новую задачу: ")
        add_task(todo_list=todo_list,new_task=new_task)
        
    elif command == 2:
        delete_task_index = int(input("Удалить задачу под номером: ")) - 1
        remove_task(delete_task_index)
        
    elif command == 3:
        complete_task_index = int(input("Выполнить задачу под номером: "))
        complete_task(complete_task_index)
        
    elif command == 4:
        sort_todo_list()
        
    elif command == 5:
        print_todo_list()
    
    else:
        print("Не верная команда")
    