from RedBlackTree import Rbt
from search import SearchRbt
from blackheight import BlackHeight
from treeheight import TreeHeight
from treesize import TreeSize

class Main:

    def __init__(self, filename):
        self.filename = filename
        self.tree = Rbt()
        
    def load(self):
        with open(self.filename) as f:
            for line in f:
                word = line.strip()
                #print(word + "\n")
                self.tree.insert(word)
    
    def insert(self,word):

        inserted = False

        if(self.lookup(word=word) == -1):
            print("Word doesn't exist, can be inserted")
            self.tree.insert(word)
            with open(self.filename, "a") as f:
                f.write(word + "\n")
            self.size = TreeSize(self.tree)
            bh = BlackHeight(self.tree)
            height = TreeHeight(self.tree)
            inserted = True

            print(f"Dictionary size: {self.size.Tree_Size()}\n")
            print(f"Tree black height: {bh.Black_Height()}")
            print(f"Tree height: {height.Tree_Height()}")
            
        else:
            self.size = TreeSize(self.tree)
            bh = BlackHeight(self.tree)
            height = TreeHeight(self.tree)

            print("Word already exists")
        
        return self.size.Tree_Size(), bh.Black_Height(), height.Tree_Height(), inserted
                  

    def lookup(self,word):
        search_tree = SearchRbt(self.tree)
        node = search_tree.search_tree_helper(self.tree.root,word)
        if(node==self.tree.nil):
            print("NO")
            return -1
            
        else:
            print("YES")
            return 1
    


