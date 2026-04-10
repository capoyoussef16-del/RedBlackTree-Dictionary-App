from RedBlackTree import Rbt
from search import SearchRbt
from blackheight import BlackHeight
from treeheight import TreeHeight

class Main:

    def __init__(self, filename):
        self.filename = filename
        self.tree = Rbt()
        self.size = 0
        
    def load(self):
        with open(self.filename) as f:
            for line in f:
                word = line.strip()
                #print(word + "\n")
                self.tree.insert(word)
                self.size += 1
        
    
    def insert(self,word):
        if(self.lookup(word=word) == -1):
            print("Word doesn't exist, can be inserted")
            self.tree.insert(word)
            with open(self.filename, "a") as f:
                f.write(word + "\n")
            self.size += 1
            bh = BlackHeight(self.tree)
            height = TreeHeight(self.tree)

            print(f"Dictionary size: {self.size}\n")
            print(f"Tree black height: {bh.Black_Height()}")
            print(f"Tree height: {height.Tree_Height()}")
            return self.size, bh.Black_Height(), height.Tree_Height()
            
        else:
            print("Word already exists")        

    def lookup(self,word):
        search_tree = SearchRbt(self.tree)
        node = search_tree.search_tree_helper(self.tree.root,word)
        if(node==self.tree.nil):
            print("NO")
            return -1
            
        else:
            print("YES")
            return 1
    
main = Main("Dictionary-1.txt")
main.load()
main.insert("bro")
main.lookup("man")



