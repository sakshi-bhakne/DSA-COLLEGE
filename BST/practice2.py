class node:
    def __init__(self,data):
        self.data = data
        self.right = None
        self.left = None
class BST:
    def __init__(self):
        self.root = None
    def insert(self,New_node):
        if self.root is None:
            self.root = New_node
            return 
        current = self.root
        while True:
            if New_node.data < current.data:
                if current.left is None:
                    current.left = New_node
                    return 
                current = current.left
            elif New_node.data > current.data:
                if current.right is None:
                    current.right = New_node
                    return
                current = current.right
            else:
                print("duplicates not allowed!")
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
            print(node.data,end = " ")
            self.inorder(node.right)
    def level_order(self):
        if self.root is None:
            print("bst is empty")
            return
        arr = [self.root]
        level = 0
        count = 0
        while count < len(arr):
            node_count = len(arr) - count
            print("\n level number: ",level,end = " ")
            for i in range(node_count):
                current = arr[count]
                count = count + 1
            print(current.data,end =" ")
            if current.left is None:
                arr.append(current.left)
            if current.right is None:
                arr.append(current.right)
            level = level + 1
        print("\n height of tree: ",level - 1)

    def delete(self,val,node):
        if node is None:
            return None
        if val < node.data:
            node.left = self.delete(node.left,val)
        if val > node.data:
            node.right = self.delete(node.right,val)
        else:
            if node.right is None and node.left is None:
                return None
            elif node.right is None:
                return node.left
            elif node.left is None:
                return node.right
            else:
                current = node.right
                while current.left is not None:
                    current = current.left
                node.data = current.data
                node.right = self.delete(node.right,current.data)
        return node

       

b1 = BST()
b1.insert(node(40))  
b1.insert(node(70))  
b1.insert(node(80))  
b1.insert(node(30))  
b1.insert(node(65))  
b1.insert(node(45))    

print("search value 70: ",b1.search(70))

print("\n inorder: ")
b1.inorder(b1.root)