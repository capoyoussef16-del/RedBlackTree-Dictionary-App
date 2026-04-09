Red=0
Black=1
class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
        self.color=Black
        self.parent=None
class Rbt:
    def __init__(self):
        self.nil=Node(0)
        self.root=self.nil  



    def right_rotate(self,node):
        leftChild=node.left
        node.left=leftChild.right
        if(leftChild.right!=self.rbt.nil):
            leftChild.right.parent=node
        leftChild.parent=node.parent
        if(node.parent==self.rbt.nil):
            self.root=leftChild
        elif(node==node.parent.right):
            node.parent.right=leftChild
        else:
            node.parent.left=leftChild
        leftChild.right=node
        node.parent=leftChild  



    def left_rotate(self,node):
        rightChild=node.right
        node.right=rightChild.left
        if(rightChild.left!=self.rbt.nil):
            rightChild.left.parent=node

        rightChild.parent=node.parent

        if(node.parent==self.rbt.nil):
            self.root=rightChild
        elif(node==node.parent.left):
            node.parent.left=rightChild
        else:
            node.parent.right=rightChild
        rightChild.left=node
        node.parent=rightChild   


    def fixInsert(self,node):
        while(node.parent.color==Red):
            if(node.parent==node.parent.parent.left):
                y=node.parent.parent.right              #Uncle

                if(y.color==Red):
                    node.parent.color=Black
                    y.color=Black
                    node.parent.parent.color=Red
                    node=node.parent.parent
                else:
                    if(node==node.parent.right):
                        node=node.parent
                        self.left_rotate(node)
                    node.parent.color=Black
                    node.parent.parent.color=Red
                    self.right_rotate(node.parent.parent)
            else:
                y=node.parent.parent.left              #Uncle

                if(y.color==Red):
                    node.parent.color=Black
                    y.color=Black
                    node.parent.parent.color=Red
                    node=node.parent.parent
                else:
                    if(node==node.parent.left):
                        node=node.parent
                        self.right_rotate(node)
                    node.parent.color=Black
                    node.parent.parent.color=Red
                    self.left_rotate(node.parent.parent)
        self.root.color=Black


    def insert(self,data) :
        x=self.root
        y=self.nil
        while(x!=self.nil):
            y=x
            if(data<x.data):
                x=x.left
            else:
                x=x.right
        nNode=Node(data)
        nNode.parent=y
        if(y==self.nil):
            self.root=nNode
        elif(nNode.data<y.data):
            y.left=nNode
        else:
            y.right=nNode

        nNode.left=self.nil
        nNode.right=self.nil
        nNode.color=Red
        self.fixInsert(nNode)
    
     
