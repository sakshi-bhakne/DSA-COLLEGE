
class node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # 1. Insert operation
    def insert(self, new_node):
        if self.root is None:
            self.root = new_node
            return

        current = self.root

        while True:
            if new_node.data < current.data:
                if current.left is None:
                    current.left = new_node
                    return
                current = current.left

            else:
                if current.right is None:
                    current.right = new_node
                    return
                current = current.right

    # 2. Display scores in ascending order
    def inorder(self, node):
        if node is None:
            return

        self.inorder(node.left)
        print(node.data, end=" ")
        self.inorder(node.right)

    # 3. Find lowest score
    def find_min(self, node):
        current = node

        while current.left is not None:
            current = current.left

        return current.data

    # 3. Find highest score
    def find_max(self, node):
        current = node

        while current.right is not None:
            current = current.right

        return current.data

    # 4. Count students scoring above 50
    def count_above_50(self, node):
        if node is None:
            return 0

        count = 0

        if node.data > 50:
            count = 1

        return (count +
                self.count_above_50(node.left) +
                self.count_above_50(node.right))

    # 5. Search particular score
    def search(self, node, val):
        if node is None:
            return False

        if node.data == val:
            return True

        elif val < node.data:
            return self.search(node.left, val)

        else:
            return self.search(node.right, val)

    # 6. Delete a node
    def delete_node(self, node, val):
        if node is None:
            return None

        if val < node.data:
            node.left = self.delete_node(node.left, val)

        elif val > node.data:
            node.right = self.delete_node(node.right, val)

        else:
            # Case 1: No child
            if node.left is None and node.right is None:
                return None

            # Case 2: Only right child
            elif node.left is None:
                return node.right

            # Case 3: Only left child
            elif node.right is None:
                return node.left

            # Case 4: Two children
            else:
                successor = self.find_min_node(node.right)
                node.data = successor.data
                node.right = self.delete_node(
                    node.right, successor.data)

        return node

    # Find minimum node for deletion
    def find_min_node(self, node):
        current = node

        while current.left is not None:
            current = current.left

        return current

    # 7. Calculate sum of scores
    def sum_scores(self, node):
        if node is None:
            return 0

        return (node.data +
                self.sum_scores(node.left) +
                self.sum_scores(node.right))

    # Count total students
    def total_nodes(self, node):
        if node is None:
            return 0

        return (1 +
                self.total_nodes(node.left) +
                self.total_nodes(node.right))


# MAIN PROGRAM

b1 = BST()

# 1. Insert examination scores
b1.insert(node(45))
b1.insert(node(78))
b1.insert(node(32))
b1.insert(node(89))
b1.insert(node(56))
b1.insert(node(92))
b1.insert(node(67))
b1.insert(node(34))
b1.insert(node(85))
b1.insert(node(73))
b1.insert(node(61))
b1.insert(node(98))

# 2. Display ascending order
print("Scores in ascending order:")
b1.inorder(b1.root)

# 3. Find lowest and highest score
print("\nLowest score:", b1.find_min(b1.root))
print("Highest score:", b1.find_max(b1.root))

# 4. Count students scoring above 50
print("Students scoring above 50:",
      b1.count_above_50(b1.root))

# 5. Search a particular score
val = int(input("\nEnter score to search: "))

if b1.search(b1.root, val):
    print("Score found")
else:
    print("Score not found")

# 6. Delete node 67
b1.root = b1.delete_node(b1.root, 67)

print("\nScores after deleting 67:")
b1.inorder(b1.root)

# 7. Calculate average
total = b1.sum_scores(b1.root)
count = b1.total_nodes(b1.root)

average = total / count

print("\nTotal scores:", total)
print("Total students:", count)
print("Average score:", round(average, 2))
