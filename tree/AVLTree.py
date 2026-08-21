from BsTree import*
import random
#===========================================================================================================
#AVL Tree (균형 탐색 트리)
#===========================================================================================================
class AVLTree(BSTree):
    def __init__(self, value):
        super().__init__(value)
        self.height = 1     # Btree의 속성 
    #===========================================================================================================
    #현재 노드를 기준으로 왼쪽 오른쪽 자식의 height 정보를 참고히려
    def updateHeight(self):
        heightLeft = 0
        heightRight = 0

        # if self.left is not None:
        #     heightLeft = self.left.height
        # if self.right is not None:
        #     heightRight = self.right.height
        #               ↓ 간결화
        heightLeft =0 if self.left is None else self.left.height
        heightRight =0 if self.right is None else self.right.height

        self.height = max(heightLeft,heightRight)+1
    #===========================================================================================================
    #주어진 노드(self)의 균형인수 (balance factor:bf)를 계산하여 반환
    #균형인수 = 왼쪽 트리의 높이 - 오른쪽 트리의 높이
    #===========================================================================================================
    def balanceFactor(self):
            heightLeft = 0 if self.left is None else self.left.height
            heightRight = 0 if self.right is None else self.right.height
            return heightLeft - heightRight
    #===========================================================================================================
    #오른쪽 회전 
    def rotateRight(self):
        newRoot = self.left
        temp = newRoot.right

        newRoot.right = self
        self.left =temp

        #높이(height)가 변경된 두 노드(self, newRoot)의 height를 갱신
        self.updateHeight()
        newRoot.updateHeight()

        return newRoot
    #===========================================================================================================
    #왼쪽 회전
    def rotateLeft(self):
         newRoot = self.right
         temp = newRoot.left

         newRoot.left =  self
         self.right = temp

         self.updateHeight()
         newRoot.updateHeight()

         return newRoot
    #===========================================================================================================
    #AVL Tree의 개념에 맞게 균형을 맞춘다
    def rabalance(self):
        balance = self.balanceFactor()
        #LL회전
        if balance > 1 and self.left.balanceFactor() >= 0:
            return self.rotateRight()

        #RR회전
        if balance < -1 and self.right.balanceFactor() <= 0:
             return self.rotateLeft()
        
        #LR회전
        if balance > 1 and self.left.balanceFactor() < 0:
             self.left = self.left.rotateLeft()
             return self.rotateRight()
        
        #RL 회전
        if balance < -1 and self.right.balanceFactor() > 0:
             self.right = self.right.rotateRight()
             return self.rotateLeft()
        return self
    #===========================================================================================================
    #AVL Tree 노드를 새로 생성하여 추가한다
    #AVLTree.insert()는 BSTree.insert()를 overriding
    def insert(self, value):
        if value < self.key:
            if self.left is not None:
                self.left = self.left.insert(value)
            else:
                self.left = AVLTree(value)

        elif value > self.key:
            if self.right is not None:
                self.right = self.right.insert(value)
            else:
                self.right = AVLTree(value)

        else:
            print(f"AVLTree.insert(): {value} 값 중복")
            return self

        self.updateHeight()
        return self.rabalance()


    #===========================================================================================================
#===========================================================================================================
avl = AVLTree(100)
avl.printTree()

for i in range(30):
    value = random.randint(10,200)
    value =  int (input("새노드값:"))
    avl = avl.insert(value)
    print("--------------------------")
    avl.printTree()
    if value ==0:
        break
