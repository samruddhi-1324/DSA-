
class BST:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Insert a node
def insert(root, data):
    if root is None:
        return BST(data)

    if data < root.data:
        root.left = insert(root.left, data)
    else:
        root.right = insert(root.right, data)

    return root


# Display scores in ascending order
def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)


# Find lowest score
def lowest(root):
    while root.left:
        root = root.left
    return root.data


# Find highest score
def highest(root):
    while root.right:
        root = root.right
    return root.data


# Count scores above 50
def count_above_50(root):
    if root is None:
        return 0

    count = 1 if root.data > 50 else 0

    return count + count_above_50(root.left) + count_above_50(root.right)


# Search a score
def search(root, key):
    if root is None:
        return False

    if root.data == key:
        return True
    elif key < root.data:
        return search(root.left, key)
    else:
        return search(root.right, key)


# Delete a node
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


# Calculate average
def average(root):
    def calculate(root):
        if root is None:
            return 0, 0

        left_sum, left_count = calculate(root.left)
        right_sum, right_count = calculate(root.right)

        total = left_sum + right_sum + root.data
        count = left_count + right_count + 1

        return total, count

    total, count = calculate(root)
    return total / count


# Main Program
scores = [45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98]

root = None

# 1. Insert scores
for score in scores:
    root = insert(root, score)

print("Scores inserted successfully")

# 2. Display ascending order
print("\nAscending order:")
inorder(root)

# 3. Highest and lowest
print("\n\nLowest score:", lowest(root))
print("Highest score:", highest(root))

# 4. Count above 50
print("Students scoring above 50:", count_above_50(root))

# 5. Search a score
key = int(input("\nEnter score to search: "))

if search(root, key):
    print("Score found")
else:
    print("Score not found")

# 6. Delete node 67
root = delete(root, 67)

print("\nAfter deleting 67:")
inorder(root)

# 7. Average score
print("\n\nAverage score:", round(average(root), 2))
