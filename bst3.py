
class Node:

    def __init__(self, tracking_id, weight, status):
        self.tracking_id = tracking_id
        self.weight = weight
        self.status = status
        self.left = None
        self.right = None


class CourierBST:

    def __init__(self):
        self.root = None

    # 1. Insert Parcel
    def insert(self, tracking_id, weight, status):

        new_node = Node(tracking_id, weight, status)

        if self.root is None:
            self.root = new_node
            print("Parcel added successfully!")
            return

        current = self.root

        while True:

            if tracking_id < current.tracking_id:

                if current.left is None:
                    current.left = new_node
                    print("Parcel added successfully!")
                    return
                else:
                    current = current.left

            elif tracking_id > current.tracking_id:

                if current.right is None:
                    current.right = new_node
                    print("Parcel added successfully!")
                    return
                else:
                    current = current.right

            else:
                print("Tracking ID already exists!")
                return

    # 2. Search Parcel
    def search(self, tracking_id):

        current = self.root

        while current is not None:

            if tracking_id == current.tracking_id:
                print("\nParcel Found!")
                print("Tracking ID:", current.tracking_id)
                print("Weight:", current.weight)
                print("Status:", current.status)
                return current

            elif tracking_id < current.tracking_id:
                current = current.left

            else:
                current = current.right

        print("Parcel not found.")
        return None

    # 3. Find Minimum Node
    def find_min(self, node):

        while node.left is not None:
            node = node.left

        return node

    # Delete Helper
    def delete_node(self, root, tracking_id):

        if root is None:
            return None

        if tracking_id < root.tracking_id:
            root.left = self.delete_node(root.left, tracking_id)

        elif tracking_id > root.tracking_id:
            root.right = self.delete_node(root.right, tracking_id)

        else:

            # Case 1: No child
            if root.left is None and root.right is None:
                return None

            # Case 2: One child
            elif root.left is None:
                return root.right

            elif root.right is None:
                return root.left

            # Case 3: Two children
            else:
                temp = self.find_min(root.right)

                root.tracking_id = temp.tracking_id
                root.weight = temp.weight
                root.status = temp.status

                root.right = self.delete_node(
                    root.right, temp.tracking_id
                )

        return root

    # 3. Delete Parcel
    def delete(self, tracking_id):

        if self.search_node(tracking_id) is None:
            print("Parcel not found. Cannot delete.")
        else:
            self.root = self.delete_node(self.root, tracking_id)
            print("Parcel deleted successfully!")

    def search_node(self, tracking_id):

        current = self.root

        while current is not None:

            if tracking_id == current.tracking_id:
                return current

            elif tracking_id < current.tracking_id:
                current = current.left

            else:
                current = current.right

        return None

    # 4. Update Delivery Status
    def update_status(self):

        tracking_id = int(input("Enter Tracking ID: "))

        parcel = self.search_node(tracking_id)

        if parcel is None:
            print("Parcel not found.")
        else:
            print("1. Booked")
            print("2. In Transit")
            print("3. Delivered")

            choice = int(input("Select new status: "))

            if choice == 1:
                parcel.status = "Booked"

            elif choice == 2:
                parcel.status = "In Transit"

            elif choice == 3:
                parcel.status = "Delivered"

            else:
                print("Invalid status!")
                return

            print("Delivery status updated successfully!")


    # 5. Display All Parcels (Inorder Traversal)
    def display_all(self, root):

        if root is not None:

            self.display_all(root.left)

            print("Tracking ID:", root.tracking_id)
            print("Weight:", root.weight, "kg")
            print("Status:", root.status)
            print("----------------------")

            self.display_all(root.right)

    # 6. Display In Transit Parcels
    def display_in_transit(self, root):

        if root is not None:

            self.display_in_transit(root.left)

            if root.status == "In Transit":
                print("Tracking ID:", root.tracking_id)
                print("Weight:", root.weight, "kg")
                print("Status:", root.status)
                print("----------------------")

            self.display_in_transit(root.right)

    

# Main Program
obj = CourierBST()

while True:

    print("\n===== COURIER PARCEL TRACKING SYSTEM =====")
    print("1. Insert New Parcel")
    print("2. Search Parcel")
    print("3. Delete Parcel")
    print("4. Update Delivery Status")
    print("5. Display All Parcels")
    print("6. Display In Transit Parcels")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        tracking_id = int(input("Enter Tracking ID: "))
        weight = float(input("Enter Parcel Weight (kg): "))

        print("1. Booked")
        print("2. In Transit")
        print("3. Delivered")

        status_choice = int(input("Enter Delivery Status: "))

        if status_choice == 1:
            status = "Booked"
        elif status_choice == 2:
            status = "In Transit"
        elif status_choice == 3:
            status = "Delivered"
        else:
            print("Invalid status!")
            continue

        obj.insert(tracking_id, weight, status)

    elif choice == 2:

        tracking_id = int(input("Enter Tracking ID to search: "))
        obj.search(tracking_id)

    elif choice == 3:

        tracking_id = int(input("Enter Tracking ID to delete: "))
        obj.delete(tracking_id)

    elif choice == 4:
        obj.update_status()

    elif choice == 5:

       if obj.root is None:
         print("No parcels available.")
       else:
        print("\nAll Parcel Records (Ascending Order):")
        obj.display_all(obj.root)

    elif choice == 6:

       print("\nIn Transit Parcels:")

       if obj.root is None:
        print("No parcels available.")
       else:
        obj.display_in_transit(obj.root)

    elif choice == 7:
        print("Exiting Courier Parcel Tracking System...")
        break

    else:
        print("Invalid choice! Please enter 1 to 7.")
