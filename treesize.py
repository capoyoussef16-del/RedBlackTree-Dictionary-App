from RedBlackTree import Rbt
from RedBlackTree import Node
class TreeSize:
    def __init__(self,rbt):
        self.rbt=rbt
    def calculate_Tree_Size(self,node):
        if(node==self.rbt.nil):
            return 0
        left_Height=self.calculate_Tree_Size(node.left)
        right_Height=self.calculate_Tree_Size(node.right)
        return left_Height+right_Height+1
    def Tree_Size(self):
        return self.calculate_Tree_Size(self.rbt.root)
        
