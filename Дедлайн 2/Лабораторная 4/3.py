tasks = []

while True:
    print("\nМеню:")
    print("1 - Показать все задачи")
    print("2 - Добавить задачу")
    print("3 - Отметить задачу как выполненную (удалить)")
    print("4 - Выйти")
    
    choice = input("Выберите действие: ").strip()
    
    if choice == "1":
        if not tasks:
            print("Список задач пуст.")
        else:
            print("Ваши задачи:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
                
    elif choice == "2":
        task = input("Введите описание задачи: ").strip()
        if task:
            tasks.append(task)
            print("Задача добавлена!")
            
    elif choice == "3":
        if not tasks:
            print("Список задач пуст, удалять нечего.")
            continue
            
        print("Ваши задачи:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")
            
        num_str = input("Какую задачу выполнили? ").strip()
        if num_str.isdigit():
            idx = int(num_str) - 1
            if 0 <= idx < len(tasks):
                removed = tasks.pop(idx)
                print(f'Задача "{removed}" удалена!')
            else:
                print("Задачи с таким номером нет.")
        else:
            print("Введите корректный номер.")
            
    elif choice == "4":
        print("Выход из программы...")
        break
    else:
        print("Неверная команда.")
