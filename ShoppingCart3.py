# Online Shopping Cart - Complete Program (Steps 1-10)


# STEP 1: ItemToPurchase class
# ============================================


class ItemToPurchase:
    # Default constructor - initializes default values
    def __init__(self):
        self.item_name = "none"
        self.item_price = 0
        self.item_quantity = 0
        self.item_description = "none"

    # Method to print item cost
    def print_item_cost(self):
        total = self.item_price * self.item_quantity
        print(
            self.item_name
            + " "
            + str(self.item_quantity)
            + " @ $"
            + str(self.item_price)
            + " = $"
            + str(total)
        )


# STEP 4: ShoppingCart class
# ============================================


class ShoppingCart:
    # Parameterized constructor with default values
    def __init__(self, customer_name="none", current_date="January 1, 2020"):
        self.customer_name = customer_name
        self.current_date = current_date
        self.cart_items = []

    # Add item to cart
    def add_item(self, item):
        self.cart_items.append(item)

    # Remove item from cart by name
    def remove_item(self, item_name):
        found = False

        for item in self.cart_items:
            if item.item_name == item_name:
                self.cart_items.remove(item)
                found = True
                break

        if found == False:
            print("Item not found in cart. Nothing removed.")

    # Modify item's description, price, and/or quantity
    def modify_item(self, modified_item):
        found = False

        for item in self.cart_items:
            if item.item_name == modified_item.item_name:
                found = True

                # Only update if NOT default value
                if modified_item.item_description != "none":
                    item.item_description = modified_item.item_description

                if modified_item.item_price != 0:
                    item.item_price = modified_item.item_price

                if modified_item.item_quantity != 0:
                    item.item_quantity = modified_item.item_quantity

                break

        if found == False:
            print("Item not found in cart. Nothing modified.")

    # Return total quantity of all items
    def get_num_items_in_cart(self):
        total = 0
        for item in self.cart_items:
            total = total + item.item_quantity
        return total

    # Return total cost of all items
    def get_cost_of_cart(self):
        total = 0
        for item in self.cart_items:
            total = total + (item.item_price * item.item_quantity)
        return total

    # Output total of objects in cart
    def print_total(self):
        print(self.customer_name + "'s Shopping Cart - " + self.current_date)
        print("Number of Items: " + str(self.get_num_items_in_cart()))

        if len(self.cart_items) == 0:
            print("SHOPPING CART IS EMPTY")
        else:
            print()
            for item in self.cart_items:
                item.print_item_cost()

        print()
        print("Total: $" + str(self.get_cost_of_cart()))

    # Output each item's description
    def print_descriptions(self):
        print(self.customer_name + "'s Shopping Cart - " + self.current_date)
        print()
        print("Item Descriptions")
        for item in self.cart_items:
            print(item.item_name + ": " + item.item_description)


# STEP 5: print_menu() function
# ============================================


def print_menu(cart):
    choice = ""

    while choice != "q":
        # Print menu
        print()
        print("MENU")
        print("a - Add item to cart")
        print("r - Remove item from cart")
        print("c - Change item quantity")
        print("i - Output items' descriptions")
        print("o - Output shopping cart")
        print("q - Quit")
        print()
        choice = input("Choose an option:\n")

        # STEP 8: Add item to cart
        if choice == "a":
            print()
            print("ADD ITEM TO CART")

            new_item = ItemToPurchase()
            new_item.item_name = input("Enter the item name:\n")
            new_item.item_description = input("Enter the item description:\n")
            new_item.item_price = int(input("Enter the item price:\n"))
            new_item.item_quantity = int(input("Enter the item quantity:\n"))

            cart.add_item(new_item)

        # STEP 9: Remove item from cart
        elif choice == "r":
            print()
            print("REMOVE ITEM FROM CART")

            name = input("Enter name of item to remove:\n")
            cart.remove_item(name)

        # STEP 10: Change item quantity
        elif choice == "c":
            print()
            print("CHANGE ITEM QUANTITY")

            # Create new ItemToPurchase object
            modified_item = ItemToPurchase()
            modified_item.item_name = input("Enter the item name:\n")
            modified_item.item_quantity = int(input("Enter the new quantity:\n"))

            cart.modify_item(modified_item)

        # STEP 6: Output items' descriptions
        elif choice == "i":
            print()
            print("OUTPUT ITEMS' DESCRIPTIONS")
            cart.print_descriptions()

        # STEP 6: Output shopping cart
        elif choice == "o":
            print()
            print("OUTPUT SHOPPING CART")
            cart.print_total()

        elif choice == "q":
            pass

        else:
            # Invalid choice - loop continues
            pass


# MAIN SECTION
# ============================================

# STEP 7: Prompt for customer name and date
print("Enter customer's name:")
customer_name = input()

print("Enter today's date:")
today_date = input()

print()

# Create ShoppingCart object
cart = ShoppingCart(customer_name, today_date)

# Output name and date
print("Customer name: " + cart.customer_name)
print("Today's date: " + cart.current_date)

# Call print_menu
print_menu(cart)
