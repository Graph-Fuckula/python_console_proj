from colors import Color
from storage import Task, save_file, load_task
from datetime import datetime

def sort_tasks(tasks):
    # Задаем вес для каждого приоритета (чем меньше цифра, тем выше задача)
    priority_weights = {
        "important": 1,
        "less important": 2,
        "not important": 3
    }
    # Сортируем. Если пользователь ввел что-то другое, отправляем задачу в конец (вес 4)
    return sorted(tasks, key=lambda t: priority_weights.get(t.priority.strip().lower(), 4))

def add_task(): #Добавление новой задача
    task_list = load_task() #Загрузка списка из storage.py

    print(f"\n{Color.BLUE}* Creating new task *{Color.RESET}") #Сбор параметров задачи
    name = input("\nTitle: ")
    description = input("Description: ")
    deadline = input("Deadline: ")
    priority = input("Priority: (important), (less important), (not important) ")
    status = input("Status: (Done), (In progress), (Not Done) ")
    date = datetime.now()

    new_task = Task(name, description, deadline, priority, status, date) #Запись в переменную new_task
    task_list.append(new_task) #Добавление в список

    save_file(task_list) #Сохраняет файл
    print(f"\n{Color.GREEN}The task has been recorded.{Color.RESET}")


def task_list(): #Вывод списка
    tasks = load_task() #Загрузка списка из storage.py
    tasks = sort_tasks(tasks)

    print(f"\n{Color.BLUE}Task list:{Color.RESET}")

    if not tasks: #Если список пуст, то программа скажет об этом
        print(f"\n{Color.RED}There's no tasks yet.{Color.RESET}")
        return
    
    for i, task in enumerate(tasks, 1): #Цикл перебирает массив задач и пишет их пользователю, "enumerate" присваивает каждой свой номер

        print(f"\n----- {i}. {task.name}-----")
        print(f"Task Description: {task.description}")
        print(f"Deadline: {task.deadline}")
        print(f"Task priority: {task.priority}")
        print(f"Date of creation: {task.date[:16]}")
        print(f"-----{task.status}-----\n")


def task_del(): #Функция удаления задач
    tasks = load_task() #Загрузка списка из storage.py
    tasks = sort_tasks(tasks)

    print(f"\n{Color.BLUE}Tasks to remove:{Color.RESET}\n") 

    if not tasks: #Если список пуст, то программа скажет об этом
            print(f"\n{Color.RED}There's no tasks yet.{Color.RESET}\n")
            return
    
    for i, task in enumerate(tasks, 1): #Цикл перебирает задачи и выводит их
        print(f"{i}. {task.name}")

    print(f"\n{Color.BLUE}Select number of the task to remove:{Color.RESET}\n")

    number = int(input("number: ")) #Берем номер задачи от пользователя
    index = number - 1 #Вычисляем индекс задачи 
    if 0 <= index < len(tasks): #Проверяем, есть ли вообще задача под этим номером
         removed_task = tasks.pop(index) #Перезаписываем список без выбранной задачи
         save_file(tasks) #Сохраняем новый список
         print(f"\n{Color.GREEN}Task has been succesfully removed!{Color.RESET}\n")
    else:
         print(f"\n{Color.RED}There's no task with number {number}{Color.RESET}.\n")

def task_done(): #Выполнение задач
     
     tasks = load_task() #Загрузка списка из storage.py
     tasks = sort_tasks(tasks)

     print("\nTasks to do:\n") 

     if not tasks: #Если список пуст, то программа скажет об этом
                 print(f"\n{Color.RED}There's no tasks yet.{Color.RESET}\n")
                 return
     for i, task in enumerate(tasks, 1): #Цикл перебирает задачи и выводит их
             print(f"{i}. {task.name}")
     
     print(f"\n{Color.BLUE}Select number of the task to mark as done:{Color.RESET}\n")
     number = int(input("number: ")) #Берем номер задачи от пользователя
     index = number - 1 #Вычисляем индекс задачи 
     
     if 0 <= index < len(tasks): #Проверяем, есть ли вообще задача под этим номером
           marked_task = tasks[index].status = "Done" #Меняем статус на "Done"
           save_file(tasks) #Сохраняем
           print(f"\n{Color.GREEN}Task has been succesfully marked as done!{Color.RESET}\n")
     else:
          print(f"\n{Color.RED}There's no task with number {number}{Color.RESET}.\n")

def task_in_progress(): #Отметка задач как "В процессе"
     
     tasks = load_task() #Загрузка списка из storage.py
     tasks = sort_tasks(tasks)

     print("\nTasks to do:\n") 

     if not tasks: #Если список пуст, то программа скажет об этом
                 print(f"\n{Color.RED}There's no tasks yet.{Color.RESET}\n")
                 return
     for i, task in enumerate(tasks, 1): #Цикл перебирает задачи и выводит их
             print(f"{i}. {task.name}")
     
     print(f"\n{Color.BLUE}Select number of the task to mark as in progress:{Color.RESET}\n")
     number = int(input("number: ")) #Берем номер задачи от пользователя
     index = number - 1 #Вычисляем индекс задачи 
     
     if 0 <= index < len(tasks): #Проверяем, есть ли вообще задача под этим номером
           marked_task = tasks[index].status = "In progress" #Меняем статус на "In progress"
           save_file(tasks) #Сохраняем
           print(f"\n{Color.GREEN}Task has been succesfully marked as In progress!{Color.RESET}\n")
     else:
          print(f"\n{Color.RED}There's no task with number {number}{Color.RESET}.\n")

def task_not_done(): #Отметка задач как "Не готово"
     
     tasks = load_task() #Загрузка списка из storage.py
     tasks = sort_tasks(tasks)

     print("\nTasks to do:\n") 

     if not tasks: #Если список пуст, то программа скажет об этом
                 print(f"\n{Color.RED}There's no tasks yet.{Color.RESET}\n")
                 return
     for i, task in enumerate(tasks, 1): #Цикл перебирает задачи и выводит их
             print(f"{i}. {task.name}")
     
     print(f"\n{Color.BLUE}Select number of the task to mark as not done:{Color.RESET}\n")
     number = int(input("number: ")) #Берем номер задачи от пользователя
     index = number - 1 #Вычисляем индекс задачи 
     
     if 0 <= index < len(tasks): #Проверяем, есть ли вообще задача под этим номером
           marked_task = tasks[index].status = "Not done" #Меняем статус на "Not done"
           save_file(tasks) #Сохраняем
           print(f"\n{Color.GREEN}Task has been succesfully marked as not done!{Color.RESET}\n")
     else:
          print(f"\n{Color.RED}There's no task with number {number}{Color.RESET}.\n")

def task_list_done():  # Список готовых задач
    tasks = load_task()
    tasks = sort_tasks(tasks)
    
    # Фильтруем задачи
    filtered = [t for t in tasks if t.status.strip().lower() == "done"]
    
    print(f"\n{Color.BLUE}Done tasks:\n{Color.RESET}")

    if not filtered:
        print(f"\n{Color.RED}There's no done tasks yet.\n{Color.RESET}")
        return
    for i, task in enumerate(filtered, 1):
        print(f"\n----- {i}. {task.name}-----")
        print(f"Task Description: {task.description}")
        print(f"Deadline: {task.deadline}")
        print(f"Task priority: {task.priority}")
        print(f"Date of creation: {task.date[:16]}")
        print(f"-----{task.status}-----\n")
def task_list_not_done():  # Список готовых задач
    tasks = load_task()
    tasks = sort_tasks(tasks)
    
    # Фильтруем задачи
    filtered = [t for t in tasks if t.status.strip().lower() == "not done"]
    
    print(f"\n{Color.BLUE}Not done tasks:\n{Color.RESET}")

    if not filtered:
        print(f"\n{Color.RED}There's no done tasks yet.\n{Color.RESET}")
        return
    for i, task in enumerate(filtered, 1):
        print(f"\n----- {i}. {task.name}-----")
        print(f"Task Description: {task.description}")
        print(f"Deadline: {task.deadline}")
        print(f"Task priority: {task.priority}")
        print(f"Date of creation: {task.date[:16]}")
        print(f"-----{task.status}-----\n")
def task_list_in_progress():  # Список готовых задач
    tasks = load_task()
    tasks = sort_tasks(tasks)
    
    # Фильтруем задачи
    filtered = [t for t in tasks if t.status.strip().lower() == "in progress"]
    
    print(f"\n{Color.BLUE}Tasks in progress:\n{Color.RESET}")

    if not filtered:
        print(f"\n{Color.RED}There's no done tasks yet.\n{Color.RESET}")
        return
    for i, task in enumerate(filtered, 1):
        print(f"\n----- {i}. {task.name}-----")
        print(f"Task Description: {task.description}")
        print(f"Deadline: {task.deadline}")
        print(f"Task priority: {task.priority}")
        print(f"Date of creation: {task.date[:16]}")
        print(f"-----{task.status}-----\n")