
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def insert(root, data):
    if root is None:
        return Node(data)

    if data < root.data:
        root.left = insert(root.left, data)
    else:
        root.right = insert(root.right, data)

    return root


# Display in ascending order
def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)


# Find highest score
def highest(root):
    while root.right:
        root = root.right
    return root.data


# Find lowest score
def lowest(root):
    while root.left:
        root = root.left
    return root.data


# Count scores above 50
def count(root):
    if root is None:
        return 0

    if root.data > 50:
        return 1 + count(root.left) + count(root.right)

    return count(root.left) + count(root.right)


# Search score
def search(root, key):
    if root is None:
        return False

    if root.data == key:
        return True
    elif key < root.data:
        return search(root.left, key)
    else:
        return search(root.right, key)


# Delete score
def delete(root, key):
    if root is None:
        return None

    if key < root.data:
        root.left = delete(root.left, key)

    elif key > root.data:
        root.right = delete(root.right, key)

    else:
        if root.left is None:
            return root.right
        elif root.right is None:
            return root.left

        temp = root.right
        while temp.left:
            temp = temp.left

        root.data = temp.data
        root.right = delete(root.right, temp.data)

    return root


# Calculate sum and count
def total(root):
    if root is None:
        return 0

    return root.data + total(root.left) + total(root.right)


def count_nodes(root):
    if root is None:
        return 0

    return 1 + count_nodes(root.left) + count_nodes(root.right)


# Main program
root = None

while True:
    print("\n===== ONLINE EXAMINATION RESULT =====")
    print("1. Insert Scores")
    print("2. Display Ascending Order")
    print("3. Highest and Lowest Score")
    print("4. Count Scores Above 50")
    print("5. Search Score")
    print("6. Delete Score")
    print("7. Average Score")
    print("8. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        n = int(input("How many scores? "))

        for i in range(n):
            score = int(input("Enter score: "))

            if 0 <= score <= 100:
                root = insert(root, score)
            else:
                print("Invalid score")

    elif ch == 2:
        if root is None:
            print("BST is empty")
        else:
            inorder(root)
            print()

    elif ch == 3:
        if root is None:
            print("BST is empty")
        else:
            print("Highest:", highest(root))
            print("Lowest:", lowest(root))

    elif ch == 4:
        print("Students above 50:", count(root))

    elif ch == 5:
        key = int(input("Enter score to search: "))

        if search(root, key):
            print("Score found")
        else:
            print("Score not found")

    elif ch == 6:
        key = int(input("Enter score to delete: "))

        if search(root, key):
            root = delete(root, key)
            print("Score deleted")
        else:
            print("Score not found")

    elif ch == 7:
        c = count_nodes(root)

        if c == 0:
            print("BST is empty")
        else:
            avg = total(root) / c
            print("Average:", round(avg, 2))

    elif ch == 8:
        print("Thank you!")
        break

    else:
        print("Invalid choice")
