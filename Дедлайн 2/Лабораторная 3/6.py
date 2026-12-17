from random import randint, choice

# Прилавок (то, что видит покупатель и может купить)
counter = {
    "Яблоки": {"max": 20, "current": 10},
    "Бананы": {"max": 15, "current": 8},
    "Апельсины": {"max": 15, "current": 8},
    "Арбузы": {"max": 10, "current": 5}
}

# За прилавком (склад ларька)
store = {
    "Яблоки": {"max": 50, "current": 20},
    "Бананы": {"max": 40, "current": 15},
    "Апельсины": {"max": 40, "current": 15},
    "Арбузы": {"max": 25, "current": 10}
}

# Цены (продажи и закупки)
price = {
    "Яблоки": {"sale_price": 50, "purchase price": 30},
    "Бананы": {"sale_price": 70, "purchase price": 45},
    "Апельсины": {"sale_price": 80, "purchase price": 50},
    "Арбузы": {"sale_price": 200, "purchase price": 120}
}

money = 1000
day = 1

print("=== CRM система Ларька «Свежий Фрукт» ===")
print("Цель: продержаться 10 дней, не обанкротиться и дождаться поимки Ашота!\n")

while day <= 10:
    if money <= 0:
        print("\n💀 У вас кончились деньги! Придётся закрыть бизнес и уехать обратно на арбузные плантации.")
        break

    print(f"================ ДЕНЬ {day} ================")
    print(f"Баланс: {money} руб.")
    
    # Ежедневное колебание цен
    if day > 1:
        print("\n--- Изменение цен на рынке ---")
        for fruit in price:
            delta_sale = randint(-10, 15)
            delta_purch = randint(-5, 10)
            price[fruit]["sale_price"] = max(10, price[fruit]["sale_price"] + delta_sale)
            price[fruit]["purchase price"] = max(5, price[fruit]["purchase price"] + delta_purch)
            # Закупочная цена не должна превышать цену продажи
            if price[fruit]["purchase price"] >= price[fruit]["sale_price"]:
                price[fruit]["purchase price"] = max(5, price[fruit]["sale_price"] - 5)

    daily_earned = 0
    
    # Игровой цикл внутри одного дня
    while True:
        print("\n--- Текущее состояние ларька ---")
        for fruit in counter:
            c_cur, c_max = counter[fruit]["current"], counter[fruit]["max"]
            s_cur, s_max = store[fruit]["current"], store[fruit]["max"]
            s_pr = price[fruit]["sale_price"]
            p_pr = price[fruit]["purchase price"]
            print(f"{fruit:10} | Прилавок: {c_cur}/{c_max} | Склад: {s_cur}/{s_max} | Продажа: {s_pr}р | Закупка: {p_pr}р")

        print(f"\nБаланс: {money} руб. (Заработано за день: {daily_earned} руб.)")
        print("Действия:")
        print("1 - Переложить товар со склада на прилавок")
        print("2 - Закупить товар на склад")
        print("3 - Поторговать (пропустить время дня)")
        print("4 - Закончить день")
        
        action = input("Выберите действие: ").strip()
        
        if action == "1":
            fruit = input("Какой фрукт переложить? ").strip().capitalize()
            if fruit not in counter:
                print("Такого фрукта нет в ассортименте.")
                continue
            amount = int(input("Сколько штук переложить? "))
            free_space = counter[fruit]["max"] - counter[fruit]["current"]
            
            if amount <= 0:
                print("Количество должно быть больше нуля.")
            elif amount > store[fruit]["current"]:
                print(f"Недостаточно товара за прилавком! Доступно: {store[fruit]['current']}")
            elif amount > free_space:
                print(f"На прилавке недостаточно места! Свободно мест: {free_space}")
            else:
                store[fruit]["current"] -= amount
                counter[fruit]["current"] += amount
                print(f"Переложено {amount} шт. ({fruit}) на прилавок.")
                
        elif action == "2":
            fruit = input("Какой фрукт закупить? ").strip().capitalize()
            if fruit not in store:
                print("Такого фрукта нет в ассортименте.")
                continue
            amount = int(input("Сколько штук закупить? "))
            free_space = store[fruit]["max"] - store[fruit]["current"]
            cost = amount * price[fruit]["purchase price"]
            
            if amount <= 0:
                print("Количество должно быть больше нуля.")
            elif amount > free_space:
                print(f"На складе за прилавком не хватит места! Свободно: {free_space}")
            elif cost > money:
                print(f"Недостаточно денег! Нужно {cost} руб., у вас {money} руб.")
            else:
                money -= cost
                store[fruit]["current"] += amount
                print(f"Закуплено {amount} шт. ({fruit}) за {cost} руб.")
                
        elif action == "3":
            # Симуляция прихода покупателей
            print("\n--- Идёт торговля ---")
            for fruit in counter:
                if counter[fruit]["current"] > 0 and randint(1, 100) <= 65:
                    sold_qty = randint(1, min(4, counter[fruit]["current"]))
                    earned = sold_qty * price[fruit]["sale_price"]
                    counter[fruit]["current"] -= sold_qty
                    money += earned
                    daily_earned += earned
                    print(f"Покупатель купил {sold_qty} шт. ({fruit}) на сумму {earned} руб.!")
                elif counter[fruit]["current"] == 0:
                    print(f"Покупатель хотел купить {fruit}, но прилавок пуст!")
                    
            # Шанс 20% на визит Ашота посреди дня
            if randint(1, 100) <= 20:
                available_fruits = [f for f in counter if counter[f]["current"] > 0]
                if available_fruits:
                    target = choice(available_fruits)
                    steal_percent = randint(50, 100)
                    stolen = max(1, (counter[target]["current"] * steal_percent) // 100)
                    counter[target]["current"] -= stolen
                    print(f"\n⚠️ ТРЕВОГА! Подлый Ашот Похититель Арбузов ворвался в ларёк и украл {stolen} шт. ({target}) с прилавка!")
                    
        elif action == "4":
            print(f"\nДень {day} завершён. Итоговая прибыль за день: {daily_earned} руб.\n")
            day += 1
            break
        else:
            print("Неизвестная команда.")

if day > 10 and money > 0:
    print("🎉 ПОБЕДА! Прошло 10 дней. Полиция наконец-то поймала Ашота и дала ему большой срок, а ваш ларёк процветает!")

