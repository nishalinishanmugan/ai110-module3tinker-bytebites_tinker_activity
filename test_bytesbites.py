from models import Customer, FoodItem, Menu, Transaction


def test_calculate_total_with_multiple_items():
    burger = FoodItem("Burger", 10.00, "Entrees", 5)
    soda = FoodItem("Soda", 5.00, "Drinks", 4)

    transaction = Transaction()
    transaction.addItem(burger)
    transaction.addItem(soda)

    total = transaction.getTotalCost()

    assert total == 15.00


def test_order_total_is_zero_when_empty():
    transaction = Transaction()

    total = transaction.getTotalCost()

    assert total == 0


def test_filter_menu_by_category():
    burger = FoodItem("Burger", 10.00, "Entrees", 5)
    soda = FoodItem("Soda", 5.00, "Drinks", 4)
    cake = FoodItem("Cake", 6.00, "Desserts", 3)

    menu = Menu()
    menu.addItem(burger)
    menu.addItem(soda)
    menu.addItem(cake)

    drinks = menu.filterByCategory("Drinks")

    assert len(drinks) == 1
    assert drinks[0].getName() == "Soda"