class ShoppingCart:

    def __init__(self, customer_name, items=None):
        self.customer_name = customer_name
        self.items = items if items is not None else []

    #  Add item
    def add_item(self, name, price):
        if price > 0:
            self.items.append((name, price))
            print(f"{name} added successfully!")
        else:
            print("Price must be positive!")

    #  Remove item
    def remove_item(self, name):
        for item in self.items:
            if item[0] == name:
                self.items.remove(item)
                print(f"{name} removed!")
                return
        print("Item not found!")

    #  Calculate total
    def calculate_total(self):
        return sum(price for name, price in self.items)

    #  Apply discount
    def apply_discount(self):
        total = self.calculate_total()
        if total >= 3000:
            return total * 0.9
        return total

    #  Display cart
    def display_cart(self):
        print("\n------ Cart Details ------")
        print(f"Customer: {self.customer_name}")

        if not self.items:
            print("Cart is empty!")
        else:
            print("Items:")
            for name, price in self.items:
                print(f"- {name}: {price}")

        print(f"Total items: {len(self.items)}")

        total = self.calculate_total()
        final = self.apply_discount()

        print(f"Total: {total}")
        print(f"Final after discount: {final}")
        print("--------------------------\n")

    #  Clear cart
    def clear_cart(self):
        self.items.clear()
        print("Cart cleared!")

    # Combine carts
    def __add__(self, other):
        new_name = self.customer_name + " & " + other.customer_name
        new_items = self.items + other.items
        return ShoppingCart(new_name, new_items)



# Main function
def main():
    name = input("Enter customer name: ")
    cart = ShoppingCart(name)

    while True:
        print("\n1. Add Product")
        print("2. Remove Product")
        print("3. View Cart")
        print("4. Clear Cart")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            pname = input("Enter product name: ")
            try:
                price = float(input("Enter price: "))
                cart.add_item(pname, price)
            except:
                print("Invalid price!")

        elif choice == "2":
            pname = input("Enter product name to remove: ")
            cart.remove_item(pname)

        elif choice == "3":
            cart.display_cart()

        elif choice == "4":
            cart.clear_cart()

        elif choice == "5":
            print("Thank you for shopping!")
            break

        else:
            print("Invalid choice!")


# Run program
main()