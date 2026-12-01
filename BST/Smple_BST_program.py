class node:
    def __init__(self,data):
        self.data = data
        self.right = None
        self.left = None
class BST:
    def __init__(self):
        self.root = None
    def insert(self,new_node):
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
                print("Duplicate values are not allowed!")
                return
    def search(self,data):
        current = self.root
        while current is not None:
            if data == current.data:
                return True
            elif data < current.data:
                current = current.left
            else:
                current = current.right
        return False 
    def inorder(self,node):
        if node is not None:
            self.inorder(node.left)
            print(node.data,end=" ")
            self.inorder(node.right)
    def preorder(self,node):
        if node is not None:
            print(node.data,end = " ")
            self.preorder(node.left)
            self.preorder(node.right)
    def postorder(self,node):
        if node is not None:
            self.postorder(node.left)
            self.postorder(node.right)
            print(node.data,end = " ")
    def level_order(self):
        if self.root is None:
            print("BST is empty.")
            return
        arr = [self.root]
        count = 0
        level = 0
        while count < len(arr):
            node_count = len(arr) - count
            print("\n level number: ",level,end = " ")
            for i in range (node_count):
                current = arr[count]
                count = count + 1
                print(current.data,end = " ")
                if current.left:
                    arr.append(current.left)
                if current.right:
                    arr.append(current.right)
            level = level + 1
        print("\n height of the tree: ",level - 1)
    def find_min(self):
        if self.root is None:
            return None
        current = self.root
        while current.left is not None:
            current= current.left
        return current.data
    def find_max(self):
        if self.root is None:
            return None
        current = self.root
        while current.right is not None:
            current = current.right
        return current.data
    def node_count(self,node):
        if node is None:
            return 0
        return 1 + self.node_count(node.left) + self.node_count(node.right)
    def count_leaf_node(self,node):
        if node is None :
            return 0
        if node.left is None and node.right is None:
            return 1
        return self.count_leaf_node(node.left) + self.count_leaf_node(node.right)
    def non_leaf_nodes(self,node):
        if node is None:
            return 0
        if node.left is not None and node.right is not None:
            return 1
        return 1 + self.non_leaf_nodes(node.left) + self.non_leaf_node(self.right)
    def tree_height(self,node):
        if node is None:
            return 0
        left_height = self.tree_height(node.left)
        right_height = self.tree_height(node.right)
        return 1 + max(left_height,right_height)
    
    def delete_node(self,root,key):
        if root is None:
            return None

        if key < root.data:
            root.left = self.delete_node(root.left,key)

        elif key > root.data:
            root.right = self.delete_node(root.right,key)

        else:
            # Case 1: No child
            if root.left is None and root.right is None:
                return None

            # Case 2: Only right child
            elif root.left is None:
                return root.right

            # Case 2: Only left child
            elif root.right is None:
                return root.left

            # Case 3: Two children
            else:
                current = root.right

                while current.left is not None:
                    current = current.left

                root.data = current.data

                root.right = self.delete_node(root.right,current.data)

        return root



       



b1 = BST()
b1.insert(node(65))
b1.insert(node(45))
b1.insert(node(80))
b1.insert(node(67))
b1.insert(node(55))
b1.insert(node(78))
b1.insert(node(100))
b1.insert(node(85))
b1.insert(node(34))

print("search 45: ",b1.search(45))

print("inorder : ")
b1.inorder(b1.root)

print("\n preorder: ")
b1.preorder(b1.root)

print("\n postorder: ")
b1.postorder(b1.root)

print("\n level order: ")
b1.level_order()

print("Minimum: ",b1.find_min())

print("Maximum: ",b1.find_max())

print("node count: ",b1.node_count(b1.root))

print("leaf_nodes_count: ",b1.count_leaf_node(b1.root))

print("non leaf nodes : ",b1.non_leaf_nodes(b1.root))

print("tree height: ",b1.tree_height(b1.root))

print("\nBefore deleting:")
b1.inorder(b1.root)

b1.root = b1.delete_node(b1.root,45)

print("\nAfter deleting 45:")
b1.inorder(b1.root)
