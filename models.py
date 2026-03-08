# ByteBites models
# Customer: stores a customer's name and purchase history
# FoodItem: stores a food item's name, price, category, and popularity rating
# Menu: stores a collection of food items and supports filtering by category
# Transaction: stores selected food items and computes total cost


class Customer:
    def __init__(self, name):
        self.name = name
        self.purchaseHistory = []

    def getName(self):
        return self.name

    def addTransaction(self, transaction):
        self.purchaseHistory.append(transaction)

    def getPurchaseHistory(self):
        return self.purchaseHistory


class FoodItem:
    def __init__(self, name, price, category, popularityRating):
        self.name = name
        self.price = price
        self.category = category
        self.popularityRating = popularityRating

    def getName(self):
        return self.name

    def getPrice(self):
        return self.price

    def getCategory(self):
        return self.category

    def getPopularityRating(self):
        return self.popularityRating


class Menu:
    def __init__(self):
        self.items = []

    def addItem(self, foodItem):
        self.items.append(foodItem)

    def removeItem(self, foodItem):
        if foodItem in self.items:
            self.items.remove(foodItem)

    def getAllItems(self):
        return self.items

    def filterByCategory(self, category):
        return [item for item in self.items if item.category == category]

    def sortByPrice(self):
        return sorted(self.items, key=lambda item: item.price)

    def sortByPopularity(self):
        return sorted(self.items, key=lambda item: item.popularityRating, reverse=True)


class Transaction:
    def __init__(self):
        self.items = []

    def addItem(self, foodItem):
        self.items.append(foodItem)

    def getTotalCost(self):
        total = 0
        for item in self.items:
            total += item.price
        return total

    def getItems(self):
        return self.items