
class Node:
    def __init__(self, pid, name, quantity, price):
        self.pid = pid
        self.name = name
        self.quantity = quantity
        self.price = price
        self.next = None


class Supermarket:
    def __init__(self):
        self.head = None

    # 1. INSERTION - Add new product
    def add_product(self, pid, name, quantity, price):
        new_node = Node(pid, name, quantity, price)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next is not None:
            temp = temp.next

        temp.next = new_node
        print("Product added successfully!")

    # 2. SEARCHING - Search product by ID
    def search_product(self, pid):
        temp = self.head

        while temp is not None:
            if temp.pid == pid:
                print("Product Found!")
                print(temp.pid, temp.name,
                      temp.quantity, temp.price)
                return temp

            temp = temp.next

        print("Product not found!")
        return None

    # 3. UPDATION - Update product quantity
    def update_quantity(self, pid, quantity):
        temp = self.head

        while temp is not None:
            if temp.pid == pid:
                temp.quantity = quantity
                print("Quantity updated successfully!")
                return

            temp = temp.next

        print("Product not found!")

    # 4. DELETION - Delete discontinued product
    def delete_product(self, pid):
        temp = self.head
        prev = None

        while temp is not None:
            if temp.pid == pid:

                if prev is None:
                    self.head = temp.next
                else:
                    prev.next = temp.next

                print("Product deleted successfully!")
                return

            prev = temp
            temp = temp.next

        print("Product not found!")

    # 5. TRAVERSAL - Display all products
    def display_products(self):
        temp = self.head

        if temp is None:
            print("No products available!")
            return

        while temp is not None:
            print("ID:", temp.pid)
            print("Name:", temp.name)
            print("Quantity:", temp.quantity)
            print("Price:", temp.price)
            print("-------------------")

            temp = temp.next

    # 6. TRAVERSAL + COMPARISON - Highest price
    def highest_price(self):
        if self.head is None:
            print("No products available!")
            return

        temp = self.head
        highest = self.head

        while temp is not None:
            if temp.price > highest.price:
                highest = temp

            temp = temp.next

        print("Highest Price Product:")
        print(highest.pid, highest.name,
              highest.quantity, highest.price)

    # 7. TRAVERSAL + CONDITION - Low quantity products
    def low_quantity(self, limit):
        temp = self.head

        while temp is not None:
            if temp.quantity < limit:
                print(temp.pid, temp.name,
                      temp.quantity, temp.price)

            temp = temp.next


# MAIN PROGRAM
s = Supermarket()

while True:
    print("\n--- SUPERMARKET MENU ---")
    print("1. Add Product")
    print("2. Search Product")
    print("3. Update Quantity")
    print("4. Delete Product")
    print("5. Display All Products")
    print("6. Highest Price Product")
    print("7. Products Below Quantity Limit")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        pid = int(input("Enter Product ID: "))
        name = input("Enter Product Name: ")
        quantity = int(input("Enter Quantity: "))
        price = float(input("Enter Price: "))

        s.add_product(pid, name, quantity, price)

    elif choice == 2:
        pid = int(input("Enter Product ID: "))
        s.search_product(pid)

    elif choice == 3:
        pid = int(input("Enter Product ID: "))
        quantity = int(input("Enter New Quantity: "))
        s.update_quantity(pid, quantity)

    elif choice == 4:
        pid = int(input("Enter Product ID: "))
        s.delete_product(pid)

    elif choice == 5:
        s.display_products()

    elif choice == 6:
        s.highest_price()

    elif choice == 7:
        limit = int(input("Enter Quantity Limit: "))
        s.low_quantity(limit)

    elif choice == 8:
        print("Program Ended!")
        break

    else:
        print("Invalid Choice!")
