

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # Insert a Node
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

            elif new_node.data > current.data:

                if current.right is None:
                    current.right = new_node
                    return

                current = current.right

            else:
                print("Duplicate value not allowed")
                return

    # Search a value
    def search(self, data):
        current = self.root

        while current is not None:
            if data == current.data:
                return True

            elif data < current.data:
                current = current.left

            else:
                current = current.right

        return False

    # Inorder: Left - Root - Right
    def inorder(self, node):
        if node is None:
            return

        self.inorder(node.left)
        print(node.data, end=" ")
        self.inorder(node.right)

    # Preorder: Root - Left - Right
    def preorder(self, node):
        if node is None:
            return

        print(node.data, end=" ")
        self.preorder(node.left)
        self.preorder(node.right)

    # Postorder: Left - Right - Root
    def postorder(self, node):
        if node is None:
            return

        self.postorder(node.left)
        self.postorder(node.right)
        print(node.data, end=" ")

    # Level Order Traversal
    def level_order(self):
        if self.root is None:
            print("BST is empty")
            return

        arr = [self.root]
        count = 0
        level = 0

        while count < len(arr):
            node_count = len(arr) - count

            print("\nLevel:", level, end=" ")

            for i in range(node_count):
                current = arr[count]
                count += 1

                print(current.data, end=" ")

                if current.left:
                    arr.append(current.left)

                if current.right:
                    arr.append(current.right)

            level += 1

        print("\nHeight of the tree:", level - 1)

    # Find minimum
    def find_min(self):
        if self.root is None:
            return None

        current = self.root

        while current.left is not None:
            current = current.left

        return current.data

    # Find maximum
    def find_max(self):
        if self.root is None:
            return None

        current = self.root

        while current.right is not None:
            current = current.right

        return current.data

    # Count total nodes
    def count_nodes(self, node):
        if node is None:
            return 0

        return (
            1
            + self.count_nodes(node.left)
            + self.count_nodes(node.right)
        )

    # Count leaf nodes
    def count_leaf_nodes(self, node):
        if node is None:
            return 0

        if node.left is None and node.right is None:
            return 1

        return (
            self.count_leaf_nodes(node.left)
            + self.count_leaf_nodes(node.right)
        )

    # Count non-leaf nodes
    def count_non_leaf_nodes(self, node):
        if node is None:
            return 0

        if node.left is None and node.right is None:
            return 0

        return (
            1
            + self.count_non_leaf_nodes(node.left)
            + self.count_non_leaf_nodes(node.right)
        )

    # Find height
    def height(self, node):
        if node is None:
            return 0

        left_height = self.height(node.left)
        right_height = self.height(node.right)

        return 1 + max(left_height, right_height)


# Create the BST
b1 = BST()

# Insert values using Node objects
b1.insert(Node(50))
b1.insert(Node(30))
b1.insert(Node(70))
b1.insert(Node(20))
b1.insert(Node(40))
b1.insert(Node(60))
b1.insert(Node(80))


# Perform operations
print("Inorder:")
b1.inorder(b1.root)

print("\nPreorder:")
b1.preorder(b1.root)

print("\nPostorder:")
b1.postorder(b1.root)

print("\nLevel Order:")
b1.level_order()

print("\nMinimum:", b1.find_min())
print("Maximum:", b1.find_max())

print("Total Nodes:", b1.count_nodes(b1.root))
print("Leaf Nodes:", b1.count_leaf_nodes(b1.root))
print("Non-Leaf Nodes:", b1.count_non_leaf_nodes(b1.root))

print("Height:", b1.height(b1.root))

print("Search 40:", b1.search(40))
print("Search 100:", b1.search(100))
