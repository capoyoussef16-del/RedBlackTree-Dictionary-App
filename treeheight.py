from RedBlackTree import Rbt
from RedBlackTree import Node
class TreeHeight:
    def __init__(self,rbt):
        self.rbt=rbt
    def calculate_Tree_Height(self,node):
        if(node==self.rbt.nil):
            return 0
        left_Height=self.calculate_Tree_Height(node.left)
        right_Height=self.calculate_Tree_Height(node.right)
        return max(left_Height,right_Height)+1
    def Tree_Height(self):
        return self.calculate_Tree_Height(self.rbt.root)
    
            
        