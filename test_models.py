from models import Customer, FoodItem, Menu, Transaction

# Create food items
burger = FoodItem("Spicy Burger", 8.99, "Entrees", 5)
soda = FoodItem("Large Soda", 2.49, "Drinks", 4)
cake = FoodItem("Chocolate Cake", 4.99, "Desserts", 3)
fries = FoodItem("French Fries", 3.49, "Sides", 4)

# Create menu and add items
menu = Menu()
menu.addItem(burger)
menu.addItem(soda)
menu.addItem(cake)
menu.addItem(fries)

# Test filtering
drinks = menu.filterByCategory("Drinks")
print("Filtered Drinks:")
for item in drinks:
    print(item.getName())

# Test sorting by price
print("\nSorted by Price:")
for item in menu.sortByPrice():
    print(item.getName(), item.getPrice())

# Test sorting by popularity
print("\nSorted by Popularity:")
for item in menu.sortByPopularity():
    print(item.getName(), item.getPopularityRating())

# Test transaction total
transaction = Transaction()
transaction.addItem(burger)
transaction.addItem(soda)
transaction.addItem(fries)

print("\nTransaction Items:")
for item in transaction.getItems():
    print(item.getName())

print("Total Cost:", transaction.getTotalCost())

# Test customer purchase history
customer = Customer("Nisha")
customer.addTransaction(transaction)

print("\nCustomer Name:", customer.getName())
print("Number of Past Transactions:", len(customer.getPurchaseHistory()))