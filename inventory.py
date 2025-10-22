
# ========The beginning of the class==========
from tabulate import tabulate


class Shoe:
    """
    A class representing a shoe.

    Attributes:
        country (str): The country where the product is.
        code (str): The product code for the shoe.
        product (str): The name of the product.
        cost (int): The cost of the product.
        quantity (int): The number of the product in inventory.

    Methods:
        __init__(country, code, product, cost, quantity):
            initialises a new shoe instance.
        get_cost(self):
            returns the cost of the shoe instance.
        get_quantity(self):
            returns the quantity of the shoe instance.
        __str__(self):
            determines the string format of the shoe instance.
        __repr__(self):
            determines the representation of the shoe instance.
    """
    def __init__(self, country, code, product, cost, quantity):
        # Initialises the class attributes
        self.country = country
        self.code = code
        self.product = product
        self.cost = cost
        self.quantity = quantity

    def get_cost(self):
        # Return the cost of the shoes.
        return self.cost

    def get_quantity(self):
        # Return the quantity of the shoes.
        return self.quantity

    def __str__(self):
        # Returns a string representation of the class instance.
        return (
            f"Product code: {self.code},\n"
            f"Product name: {self.product},\n"
            f"Product country: {self.country},\n"
            f"Product cost: {self.cost},\n"
            f"Product quantity: {self.quantity}\n"
            )

    def __repr__(self):
        # Returns the representation of a class (also as a string).
        return str(self)


# Initialise the shoe list.
shoe_list = []


# ==========Functions outside the class==============
def read_shoes_data():
    '''
    This function will open the file inventory.txt
    and read the data from this file, then create a shoes object with this data
    and append this object into the shoes list.

    Args:
        none.

    Returns:
        shoe_list
    '''
    try:
        with open("inventory.txt", "r", encoding="utf-8") as inventory:
            # Exclude header line from loop
            next(inventory)
            # Iterate through each line of inventory
            for line in inventory:
                # Split each line using "," delimiter to parse each variable
                shoe = Shoe(*line.split(","))
                # Append to existing shoe list
                shoe_list.append(shoe)
            return (shoe_list)
    # File error handling
    except FileNotFoundError:
        print("File not found")


def capture_shoes():
    '''
    This function will allow a user to capture data
    about a shoe and use this data to create a shoe object
    and append this object inside the shoe list.

    Args:
        none.

    Returns:
        none.
    '''
    # Request string inputs
    country = input("Please enter the product country: ")
    code = input("Please enter the product code: ")
    product = input("Please enter the product name: ")
    # Request int inputs with error handling where int not entered
    while True:
        try:
            cost = int(input("Please enter the product cost: "))
        except ValueError:
            print("This is not a valid number.")
        else:
            break
    while True:
        try:
            quantity = int(input("Please enter the product quantity: "))
        except ValueError:
            print("This is not a valid number.")
        else:
            break

    # Create shoe instances based on user input
    shoe = Shoe(country, code, product, cost, quantity)
    # Append shoe instance to shoe list
    shoe_list.append(shoe)


def view_all():
    '''
    This function will iterate over the shoes list and
    print the details of the shoes. It is then organised
    in a table format using Python's tabulate module.

    Args:
        none.

    Returns:
        table of shoes from shoe_list
    '''
    # Error handling if no shoes available
    if not shoe_list:
        print("No shoes found in inventory.")
        return

    # Initialise new table to store shoe list in
    table = []

    for shoe in shoe_list:
        table.append([
            shoe.code,
            shoe.product,
            shoe.country,
            shoe.cost,
            shoe.quantity
        ])

    # Print out table using tabulate module
    print(tabulate(
        table,
        headers=["Code", "Name", "Country", "Cost", "Quantity"],
        tablefmt="grid"
    ))


def re_stock():
    '''
    This function will find the shoe object with the lowest quantity,
    ask the user if they want to add this quantity of shoes
    and then update it in the file.

    Args:
        none.

    Returns:
        none
    '''
    # Error handling if no shoes available
    if not shoe_list:
        print("No shoes in inventory.")
        return

    # Find the shoe with the lowest quantity
    lowest_stock = min(shoe_list, key=lambda shoe: int(shoe.quantity))
    print(f"\nShoe with the lowest stock: {lowest_stock}")

    # User input for stock changes
    restock = input("Would you like to restock this shoe? (yes/no): ").lower()
    if restock == 'no':
        print("No changes made.")
        return

    while True:
        try:
            additional_qty = int(input("How many items would "
                                       "you like to add?: "))
            # Create value error if negative number
            if additional_qty < 0:
                raise ValueError
            break
        except ValueError:
            print("Please enter a valid non-negative number.")

    # Update quantity in memory
    lowest_stock.quantity = int(lowest_stock.quantity) + additional_qty

    # Update quantity in inventory.txt
    try:
        with open("inventory.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()

        # Parse file into header and shoe data
        header = lines[0]
        shoe_lines = lines[1:]
        # Set new lines to just contain header for now
        updated_lines = [header]

        # Iterate through each line of shoe data and split into variables using
        # "," delimiter
        for line in shoe_lines:
            line_parts = line.strip().split(",")
            # Check if line has the correct number of variables,
            # skips those that don't
            if len(line_parts) < 5:
                continue
            # Gets just the product code
            code = line_parts[1].strip()
            if code == lowest_stock.code:
                # Replace the line with the updated data
                updated_line = (f"{lowest_stock.country},{lowest_stock.code},"
                                f"{lowest_stock.product},{lowest_stock.cost},"
                                f"{lowest_stock.quantity}\n")
                updated_lines.append(updated_line)
            else:
                updated_lines.append(line)

        # Write the updated content back to the file
        with open("inventory.txt", "w", encoding="utf-8") as f:
            f.writelines(updated_lines)

        print("Stock updated successfully!")

    except FileNotFoundError:
        print("Could not update file: inventory.txt not found.")


def search_shoe():
    '''
     This function will search for a shoe from the list
     using the shoe code and return this object so that it will be printed.

    Args:
        none.

    Returns:
        none
    '''
    # Ask user to enter product code
    user_code = input("Enter the shoe code to search: ").strip()

    for shoe in shoe_list:
        if shoe.code.lower() == user_code.lower():
            print(shoe)
            return
    # Error handling where code match not found
    print("Shoe with that code was not found.")


def value_per_item():
    '''
    This function will calculate the total value for each item,
    and then print this information on the console for all the shoes.

    Args:
        none.

    Returns:
        table of shoes from shoe_list with value
    '''
    # Initialise empty table for use later
    table = []

    # Iterate through shoe list to calculate total value
    # and append to table
    for shoe in shoe_list:
        try:
            cost = int(shoe.get_cost())
            quantity = int(shoe.get_quantity())
            value = cost * quantity
            table.append([
                shoe.code,
                shoe.product,
                cost,
                quantity,
                value
            ])
        # Error handling where cost * quantity cannot be completed
        except ValueError:
            print(f"Could not calculate the value for shoe: {shoe.code}")
            continue

    # Print out table using tabulate module
    print(tabulate(
        table,
        headers=["Code", "Product", "Cost", "Quantity", "Total Value"],
        tablefmt="grid"
    ))


def highest_qty():
    '''
    Write code to determine the product with the highest quantity and
    print this shoe as being for sale.

    Args:
        none.

    Returns:
        str: The name and code of the product with the highest quantity.
    '''
    # Find max quantity in shoe list
    highest_stock = max(shoe_list, key=lambda shoe: int(shoe.get_quantity()))

    print(f"{highest_stock.product} {highest_stock.code} "
          f"is currently for sale")


# ==========Main Menu=============
'''
Create a menu that executes each function above.

'''


def menu():
    '''
    Creates a menu that executes each function above.

    Args:
        none.

    Returns:
        str: The name and code of the product with the highest quantity.

    '''
    # Read inventory at startup
    read_shoes_data()

    while True:
        print(
            "\n===== Main Menu ======"
            "\n1 - View all inventory"
            "\n2 - Add new shoe in to inventory"
            "\n3 - Re-stock lowest quantity shoe"
            "\n4 - Search inventory by product code"
            "\n5 - Show total value of inventory"
            "\n6 - Show shoe with highest quantity"
            "\n7 - Exit")

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            print("Showing all of the inventory:")
            view_all()
        elif choice == "2":
            capture_shoes()
        elif choice == "3":
            re_stock()
        elif choice == "4":
            search_shoe()
        elif choice == "5":
            value_per_item()
        elif choice == "6":
            highest_qty()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")


# Run menu
menu()
