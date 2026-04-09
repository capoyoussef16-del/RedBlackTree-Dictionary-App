from RedBlackTree import Rbt
from RedBlackTree import Node
class SearchRbt:
    def __init__(self,rbt):
        self.rbt=rbt
    def search_tree_helper(self,node,key):
        if(node==self.rbt.nil or key==node.data):
            return node
        if(key<node.data):
            return self.search_tree_helper(node.left,key)
        return self.search_tree_helper(node.right,key) 
    def searchTree(self,key):
        return self.search_tree_helper(self.rbt.root,key)     
        

