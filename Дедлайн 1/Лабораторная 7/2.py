password = input("Придумайте пароль: ")
confirm_password = input("Подтвердите пароль: ")

if password != confirm_password:
    print("Ошибка: пароли при регистрации не совпали")
else:
    auth_password = input("Для входа введите пароль: ")
    if auth_password == password:
        print("Access")
    else:
        print("Denied")
