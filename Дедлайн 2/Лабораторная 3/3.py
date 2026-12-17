phone_book = {
    "Иван": "+79991112233",
    "Мария": "+79994445566",
    "Алексей": "+79997778899",
    "Елена": "+79990001122"
}

while True:
    print("\nВыберите действие:")
    print("1 - Показать все контакты")
    print("2 - Добавить контакт")
    print("3 - Удалить контакт")
    print("4 - Выйти")
    
    choice = input("Ваш выбор: ").strip()
    
    if choice == "1":
        if not phone_book:
            print("Телефонная книга пуста.")
        else:
            for name, phone in phone_book.items():
                print(f"{name}: {phone}")
                
    elif choice == "2":
        name = input("Введите имя контакта: ").strip()
        if name in phone_book:
            print("Контакт с подобным именем уже есть.")
        else:
            phone = input("Введите номер телефона: ").strip()
            phone_book[name] = phone
            print(f"Контакт {name} успешно добавлен.")
            
    elif choice == "3":
        name = input("Введите имя контакта для удаления: ").strip()
        if name in phone_book:
            del phone_book[name]
            print(f"Контакт {name} удалён.")
        else:
            print("Такого контакта не существует.")
            
    elif choice == "4":
        print("Выход из программы...")
        exit()
        
    else:
        print("Неверная команда. Введите число от 1 до 4.")

