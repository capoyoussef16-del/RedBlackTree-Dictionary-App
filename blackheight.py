from RedBlackTree import Rbt
from RedBlackTree import Node
Red=0
Black=1
class BlackHeight:
    def __init__(self,rbt):
        self.rbt=rbt
    def calculate_Black_Height(self, node):
     if node == self.rbt.nil:
        return 0
     left_black = self.calculate_Black_Height(node.left)
     if node.color == Black:
        return left_black + 1
     else:
        return left_black

    def Black_Height(self):
     return self.calculate_Black_Height(self.rbt.root)    