class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None

class BinaryTree:
    def __init__(self):
        self.root=None 
    
    def insert(self,data):
        new_node=Node(data)
        if self.root is None:
            self.root=new_node
        else:
            queue=[self.root]
            while queue:
                current_node=queue.pop(0)
                
                if current_node.left is None:
                    current_node.left=new_node
                    break
                else:
                    queue.append(current_node.left)
                
                if current_node.right is None:
                    current_node.right=new_node
                    break
                else:
                    queue.append(current_node.right)
    