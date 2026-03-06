


class VendingMachine:
    def __init__(self):
        # item_name -> {"price": float, "quantity": int}
        self.inventory = {}

        # running balance the customer inserts
        self.balance = 0.0

        # total sales (float)
        self.total_sales = 0.0

        # list of purchase records, each entry is (item_name, price_at_purchase_time)
        self.sales_history = []

    # ---------------------------------------------------------
    # 1b. ADD ITEM
    # ---------------------------------------------------------
    def add_item(self, name, price, quantity):
        if name in self.inventory:
            # update price + quantity
            self.inventory[name]["price"] = price
            self.inventory[name]["quantity"] += quantity
        else:
            self.inventory[name] = {"price": price, "quantity": quantity}

        print(f"{quantity} {name}(s) added to inventory")

    # ---------------------------------------------------------
    # 1c. GET ITEM PRICE
    # ---------------------------------------------------------
    def get_item_price(self, name):
        if name not in self.inventory:
            print("Invalid item")
            return None
        return self.inventory[name]["price"]

    # ---------------------------------------------------------
    # 1d. GET ITEM QUANTITY
    # ---------------------------------------------------------
    def get_item_quantity(self, name):
        if name not in self.inventory:
            print("Invalid item")
            return None
        return self.inventory[name]["quantity"]

    # ---------------------------------------------------------
    # 1e. LIST ITEMS
    # ---------------------------------------------------------
    def list_items(self):
        if len(self.inventory) == 0:
            print("No items in the vending machine")
            return

        print("Available items:")
        for name in sorted(self.inventory.keys()):
            price = self.inventory[name]["price"]
            qty = self.inventory[name]["quantity"]
            print(f"{name} (${price}): {qty} available")

    # ---------------------------------------------------------
    # 1f. INSERT MONEY
    # ---------------------------------------------------------
    def insert_money(self, amount):
        if amount in [1.0, 2.0, 5.0]:
            self.balance = round(self.balance + amount, 2)
            print(f"Balance: {self.balance}")
        else:
            print("Invalid amount")

    # ---------------------------------------------------------
    # 1g. PURCHASE
    # ---------------------------------------------------------
    def purchase(self, name):
        if name not in self.inventory:
            print("Invalid item")
            return

        price = self.inventory[name]["price"]
        qty = self.inventory[name]["quantity"]

        if qty == 0:
            print(f"Sorry {name} is out of stock")
            return

        if self.balance < price:
            print(f"Insufficient balance. Price of {name} is {price}")
            return

        # successful purchase
        self.inventory[name]["quantity"] -= 1
        self.balance = round(self.balance - price, 2)

        # sales tracking
        self.total_sales = round(self.total_sales + price, 2)
        self.sales_history.append((name, price))

        print(f"Purchased {name}")
        print(f"Balance: {self.balance}")

    # ---------------------------------------------------------
    # 1h. OUTPUT CHANGE
    # ---------------------------------------------------------
    def output_change(self):
        if self.balance > 0:
            print(f"Change: {self.balance}")
            self.balance = 0.0
        else:
            print("No change")

    # ---------------------------------------------------------
    # 1i. REMOVE ITEM
    # ---------------------------------------------------------
    def remove_item(self, name):
        if name not in self.inventory:
            print("Invalid item")
            return
        del self.inventory[name]
        print(f"{name} removed from inventory")

    # ---------------------------------------------------------
    # 1j. EMPTY INVENTORY
    # ---------------------------------------------------------
    def empty_inventory(self):
        self.inventory.clear()
        print("Inventory cleared")

    # ---------------------------------------------------------
    # 1k. GET TOTAL SALES
    # ---------------------------------------------------------
    def get_total_sales(self):
        return self.total_sales

    # ---------------------------------------------------------
    # 1l. SALES STATS
    # ---------------------------------------------------------
    def stats(self, N):
        if len(self.sales_history) == 0:
            print("No sale history in the vending machine")
            return

        # Take the last N purchases
        recent = self.sales_history[-N:]

        # Count occurrences + total price per item
        stats_dict = {}
        for item, price in recent:
            if item not in stats_dict:
                stats_dict[item] = {"count": 0, "total": 0.0}
            stats_dict[item]["count"] += 1
            stats_dict[item]["total"] = round(stats_dict[item]["total"] + price, 2)

        print(f"Sale history for the most recent {len(recent)} purchase(s):")

        for item in sorted(stats_dict.keys()):
            count = stats_dict[item]["count"]
            total = stats_dict[item]["total"]
            print(f"{item}: ${total} for {count} purchase(s)")