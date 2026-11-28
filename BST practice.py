
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:

    def __init__(self):
        self.root = None

    # 1. INSERTION
    def insert(self, root, data):
        if root is None:
            return Node(data)

        if data < root.data:
            root.left = self.insert(root.left, data)
        elif data > root.data:
            root.right = self.insert(root.right, data)

        return root

    # 2. INORDER TRAVERSAL - Ascending order
    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)

    # 3. FIND MINIMUM
    def find_min(self, root):
        while root.left is not None:
            root = root.left
        return root.data

    # 3. FIND MAXIMUM
    def find_max(self, root):
        while root.right is not None:
            root = root.right
        return root.data

    # 4. COUNT SCORES ABOVE 50
    def count_above_50(self, root):
        if root is None:
            return 0

        count = 0

        if root.data > 50:
            count = 1

        return (count +
                self.count_above_50(root.left) +
                self.count_above_50(root.right))

    # 5. SEARCHING
    def search(self, root, key):
        if root is None:
            return False

        if root.data == key:
            return True

        if key < root.data:
            return self.search(root.left, key)

        return self.search(root.right, key)

    # 6. DELETION
    def delete(self, root, key):
        if root is None:
            return None

        if key < root.data:
            root.left = self.delete(root.left, key)

        elif key > root.data:
            root.right = self.delete(root.right, key)

        else:
            # Node has no left child
            if root.left is None:
                return root.right

            # Node has no right child
            if root.right is None:
                return root.left

            # Node has two children
            temp = root.right

            while temp.left is not None:
                temp = temp.left

            root.data = temp.data
            root.right = self.delete(root.right, temp.data)

        return root

    # 7. FIND AVERAGE
    def calculate_sum(self, root):
        if root is None:
            return 0

        return (root.data +
                self.calculate_sum(root.left) +
                self.calculate_sum(root.right))

    def count_nodes(self, root):
        if root is None:
            return 0

        return (1 +
                self.count_nodes(root.left) +
                self.count_nodes(root.right))


# MAIN PROGRAM

b = BST()

scores = [45, 78, 32, 89, 56, 92,
          67, 34, 85, 73, 61, 98]

# 1. INSERT ALL SCORES
for score in scores:
    b.root = b.insert(b.root, score)

print("All scores inserted successfully!")

# 2. DISPLAY IN ASCENDING ORDER
print("\nScores in Ascending Order:")
b.inorder(b.root)

# 3. HIGHEST AND LOWEST
print("\n\nHighest Score:", b.find_max(b.root))
print("Lowest Score:", b.find_min(b.root))

# 4. COUNT ABOVE 50
print("Students scoring above 50:",
      b.count_above_50(b.root))

# 5. SEARCH A SCORE
key = 67

if b.search(b.root, key):
    print("Score", key, "Found!")
else:
    print("Score", key, "Not Found!")

# 7. AVERAGE OF ALL SCORES
total = b.calculate_sum(b.root)
count = b.count_nodes(b.root)

average = total / count

print("Total Scores:", count)
print("Average Score:", average)

# 6. DELETE NODE 67
b.root = b.delete(b.root, 67)

print("\nAfter deleting 67:")
b.inorder(b.root)
print()
