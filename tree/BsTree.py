from BTree import *
import random
#=====================================================================================
#이진 탐색 트리
#=====================================================================================
class BSTree(BTree):
    #=================================================================================
    #이진 탐색 트리에 새값을 추가한다.(추가 이후에도 이진 탐색 트리의 성질을 유지해야한다)
    #반환값 : True : 새 값이 새노드로 추가 되었을 경우 , false: 기존 노드의 값과 중복되어 새로 추가 되지 않았을 경우
    def insert(self, value):
        if value < self.key:    #추가 값이 현재 노드보다 작으면
            if self.left is None:   #왼쪽 자식 노드가 있으면
                self.left = BSTree(value)
                return True
                
            else:
                return self.left.insert(value) #왼쪽 자식에게 추가 작업을 일임 한다(재귀호출)
        elif value > self.key: #추가할 값이 현재 노드보다 크면 오른쪽 자식 방향으로 분류
            if self.right is None:
                self.right = BSTree(value)
                return True
            else: 
                return self.right.insert(value)
                
        else:   #추가할 값이 중복된경우
            print(f"BSTree.insert(): {value}가 중복됨 ")
            return False    #중복되어 새노드로 추가 되지 않았음을 보고 한다(False반환)
    #=================================================================================
    #주어진 값, value가 이진 탐색 트리에 있는 확인한다
    #변환값: 탐색값 value를 가진 노드를 반환한다 없으면 None반환
    def find(self,value):   
        if value == self.key:   #노드 자신이 찾는 값을 가진 노드인 경우
            return self         #self 자신 반환

        elif value < self.key:  #노드 자신보다 작은값을 찾은 경우
            if self.left is None:   #왼쪽 자식이 없다면
                return None # 찾는 값 없다고 리턴
            else:
                return self.left.find(value) 

        else:
            if self.right is None:
                return None
            else:
                return self.right.find(value)
    #=================================================================================
    #이진 탐색 트리에서 최소값을 찾아서 반환
    def minValue(self):
        current = self
        while current.left is not None:
            current = current.left
        return current.key
    
    #=================================================================================
    def minNode(self):
        current = self
        while current.left is not None:
            current = current.left
        return current
    #=================================================================================
    #CLI 환경을 고려하여 이진 트리를 왼쪽으로 회전 시킨 형태로 출력
    def printTree(self,prefix="",isLeft=True):
        if self.right is not None:
            self.right.printTree(prefix+ ("|   " if isLeft else "   "),False)

        print(prefix + "+-- "+ str(self.key))

        if self.left is not None:
            self.left.printTree(prefix + ("   " if isLeft else "|   "),True)
    #=================================================================================
    #트리에서 최소값을 가진 노드를 찾아서 삭제(트리구조에서 배제)한다
    def delMinNode(self):
        if self.left is None:   #본인(self)이 삭제 대상이므로
            return self.right   #본인후계자로 오른쪽 서브 트리의 root를 반환
        else:                   #왼쪽 서브트리가 있다는 것은 본인은 삭제 대상이 아님을 뜻함
            self.left = self.left.delMinNode()  #왼쪽 서브트리에게 최소 노드삭제를 맡기고 처리 결과(새노드가 될수 없음)로 갱신
            return self         #삭제 처리 후에 본인 정보를 부모에게 말함
    #=================================================================================
    #노드의 자식이 없는경우 확인하는 메서드
    def hasNoChild(self):
        return self.left is None and self.right is None
    #=================================================================================
    #주어진 값(value)을 가진 노드를 찾아서 트리에서 삭제한다. 
    def delValue(self, value):
        if value < self.key:    #삭제 대상 값이 본인 값보다 작으므로 , 본인은 삭제 대상이 아님
            if self.left is not None:   #왼쪽 서브 트리가 있으면 
                self.left = self.left.delValue(value)   #왼쪽 서브트리에게 맏기고 그 결과만 왼쪽 자식으로 갱신
            return self
        elif value > self.key:    #삭제 대상 값이 본인 값보다 작으므로 , 본인은 삭제 대상이 아님
            if self.right is not None:   #오른쪽 서브 트리가 있으면 
                self.right = self.right.delValue(value)   #오른쪽 서브트리에게 맏기고 그 결과만 오른쪽 자식으로 갱신
            return self
        else:   #본인이 삭제 대상인 경우
            if self.hasNoChild():
                return None # 본인 삭제 이후에는 후계자가 없으므로 None반환
            if self.left is None: #Case 1:오른쪽 자식만 남은 경우
                return self.right #삭제된 본인 자식을 대신할 오른쪽 자식 반환
            if self.right is None:#Case 1:왼쪽 자식만 남은 경우
                return self.left
            #본인이 삭제 대상이면서 왼쪽 오른쪽 자식 모두 있는경우(Case 2)
            target = self
            successor = target.right.minNode()  #삭제될 노드(self=target)의 후계자를 오른쪽 후손의 최소값 노드를 정한다
            successor.right = target.right.delMinNode()     #후계자의 이전 부모자식 얀결고리 해제
            successor.left = target.left    #삭제될 노드 왼쪽 트리를 후계자에게 왼쪽 자식으로 넘겨준다
            return successor
#=====================================================================================
bstree = BSTree(100)
random.seed(604)
# for i in range(10):
#     bstree.insert(random.randint(20,200))
for i in range(10,100,10):
    bstree.insert(i)
# print(bstree.insert(50))
# print(bstree.node())
# print(bstree.insert(200))
# print(bstree.node())
# print(bstree.insert(150))
# print(bstree.right.node())
# print(bstree.insert(150))

# bstree.inOrder()
# print(f"height:,{bstree.height}")
# print(f"isComplete:,{bstree.isComplete()}")
# print(f"node:,{bstree.height}")
# print(bstree.find(120))
# print(bstree.find(125))
# print(bstree.node())

bstree.printTree()
bstree.delValue(100)

print("-------------------------------------------------------")
# bstree.minNode().printTree()
# bstree.delMinNode()
bstree.printTree()

