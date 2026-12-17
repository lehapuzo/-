products = {
    "Ноутбук": {"price": 50000, "sold": 15},
    "Мышь": {"price": 1000, "sold": 45},
    "Клавиатура": {"price": 2500, "sold": 30},
    "Монитор": {"price": 30000, "sold": 8}
}

most_sold_product = ""
max_sold = -1

total_revenue = 0

top_revenue_product = ""
max_revenue = -1

for name, info in products.items():
    sold = info["sold"]
    price = info["price"]
    revenue = price * sold
    
    # 1. Самый продаваемый товар
    if sold > max_sold:
        max_sold = sold
        most_sold_product = name
        
    # 2. Общая выручка
    total_revenue += revenue
    
    # 3. Товар с наибольшей выручкой
    if revenue > max_revenue:
        max_revenue = revenue
        top_revenue_product = name

print(f"Самый продаваемый товар: {most_sold_product} ({max_sold} шт.)")
print(f"Общая выручка магазина: {total_revenue}")
print(f"Товар с наибольшей выручкой: {top_revenue_product} ({max_revenue})")
