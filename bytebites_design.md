classDiagram
    class Customer {
        -String name
        -List<Transaction> purchaseHistory
        +getName() String
        +addTransaction(Transaction) void
        +getPurchaseHistory() List~Transaction~
    }

    class FoodItem {
        -String name
        -double price
        -String category
        -int popularityRating
        +getName() String
        +getPrice() double
        +getCategory() String
        +getPopularityRating() int
    }

    class Menu {
        -List~FoodItem~ items
        +addItem(FoodItem) void
        +removeItem(FoodItem) void
        +List~FoodItem~ getAllItems()
        +List~FoodItem~ filterByCategory(String) 
    }

    class Transaction {
        -List~FoodItem~ items
        +addItem(FoodItem) void
        +double getTotalCost()
        +List~FoodItem~ getItems()
    }

    Customer "1" -- "0..*" Transaction : "purchases"
    Menu "1" o-- "0..*" FoodItem : "contains"
    Transaction "1" o-- "0..*" FoodItem : "includes"