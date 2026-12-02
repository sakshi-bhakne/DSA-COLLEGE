# Binary Search Tree 
# Online Examination Result Management- An examination department stores student examination scores in a BST. Each score is inserted as a node.
# Tasks:
# 1.	Insert the following examination scores out of 100 into the BST. 
# 45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98
# 2.	Display scores in ascending order.
# 3.	Find the highest and lowest scores.
# 4.	Count the number of students scoring above 50.
# 5.	Search for a particular score.
# 6.	Delete the node 67
# 7.	Find the average of all scores.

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
            if new_node.data > current.data:
                if current.right is None:
                    current.right = new_node
                    return
                current = current.right
    def ascending_order(self,node):
        if node is None:
            return None
        self.ascending_order(node.left)
        print(node.data,end = " ")
        self.ascending_order(node.right)
    def heighest_score(self):
        if self.root is None:
            return None
        current = self.root
        while current.right is not None:
            current = current.right
            return current.data
    def lowest_score(self):
        if self.root is None:
            return None
        current = self.root
        while current.left is not None:
            current = current.left
            return current.data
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
    def sum_score(self,node):
        if node is None:
            return 0
        return (node.data + self.sum_score(node.left) + self.sum_score(node.right))
    def total_nodes(self,node):
        if node is None:
            return 0
        return (1 + self.total_nodes(node.left) + self.total_nodes(node.right))

        

b1 = BST()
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

print("ascending order : ")
b1.ascending_order(b1.root)

print("\n heighest score: ",b1.heighest_score())

print("\n lowest score: ",b1.lowest_score())

print("search 92: ",b1.search(92))


total = b1.sum_score(b1.root)
count = b1.total_nodes((b1.root))

average = total/count

print("total score: ",total)
print("total count: ",count)
print("\n average score: ",round(average,2))

