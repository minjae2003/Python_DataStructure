from Queue import *
#===========================================================================
#이진 트리
# 노드의 자식 수가 2인 (drgree가 2인)트리
#===========================================================================

class BTree:
    def __init__(self, value):
        self.key = value
        self.left = None #생성되는 노드의 왼쪽 서브트리는 초기에는 없으므로 None
        self.right = None #생성되는 노드의 오른쪽 서브트리는 초기에는 없으므로 None
    #===========================================================================
    def __str__(self):
        return f"[{self.key}]"
    #===========================================================================
    #노드 자신과 왼쪽 자식, 오른쪽 자식 노드의 관계를 함께 표현하는 문자열 반환하기
    
    def node(self):
        #return f"{str(self.child)} <--- {self.key} ---> {r_key}"   

        l_key = self.left.key if self.left else "None"
        r_key = self.right.key if self.right else "None"
        
        return f"{l_key} <--- {self.key} ---> {r_key}"
    #===========================================================================
    #노드의 왼쪽과 오른쪽에 자식 노드를 지정하여 연결한다.
    def children(self, leftchild, rightchild):
            self.left = leftchild
            self.right = rightchild
    #===========================================================================
    #전위 순회
    #1. 노드 자신 먼저 방문 (방문-)>출력)
    #2. 왼쪽 서브 노드 트리 방문
    #3. 오른쪽 서브 노드 트리 방문
    def preOrder(self):
        print(self,end="") # 1.현재 노드 먼저 방문
        if self.left:       #왼쪽 자식이 있으면
            self.left.preOrder() #왼쪽 서브 트리에 대해서도 같은 방문 연산처리
        if self.right:#오른쪽 자식이 있으면
            self.right.preOrder()#오른 서브 트리에 대해서도 같은 방문 연산처리
    #===========================================================================
    #중위 순회
    #1. 왼쪽 서브 노드 트리 방문
    #2. 노드 자신 먼저 방문 (방문-)>출력)
    #3. 오른쪽 서브 노드 트리 방문
    def inOrder(self):        
        if self.left:       #1.왼쪽 자식이 있으면
            self.left.inOrder() #왼쪽 서브 트리에 대해서도 같은 방문 연산처리
        print(self,end="") # 2.현재 노드 먼저 방문
        if self.right:#오른쪽 자식이 있으면
            self.right.inOrder()#3.오른 서브 트리에 대해서도 같은 방문 연산처리
    #===========================================================================
    #후위 순회
    #1. 왼쪽 서브 노드 트리 방문
    #2. 오른쪽 서브 노드 트리 방문
    #3. 노드 자신 먼저 방문 (방문-)>출력)
    def postOrder(self):    
        if self.left:  #1왼쪽 자식이 있으면
            self.left.postOrder() #왼쪽 서브 트리에 대해서도 같은 방문 연산처리
        if self.right:#2.오른쪽 자식이 있으면
            self.right.postOrder()#오른 서브 트리에 대해서도 같은 방문 연산처리
        print(self,end="") # 3.현재 노드 먼저 방문
    #===========================================================================
    #레벨순회
    #레벨이 증가하는 순서대로 왼쪽에서 오른쪽으로 순서대로 방문하는 것
    def levelOrder(self):
        #방문순서를 정하기 위한 queue를 생성 (번호표발행기)
        queue = Queue()
        queue.add(self)#방문 예약을 위해 queue에 자신을 먼저 저장 

        while not queue.isEmpty():#방문해야 할 대상 노드가 queue에 남아있다면 계속한다
            node = queue.remove() #queue에서 다음방문할 노드를 꺼낸다
            print(node, end="")
            if node.left:
                queue.add(node.left)
            if node.right:
                queue.add(node.right)
        print("")
    #===========================================================================
    #트리의 노드 개수를 계산하여 반환하기
    #반환값 왼쪽 서브트리 노드개수 오른쪽 노드 개수 +1
    def nodeCount(self):
        #방문순서를 정하기 위한 queue를 생성 (번호표발행기)
        count=1 #자신을 개수를 먼저 합산
        if self.left:
            count+= self.left.nodeCount()
        if self.right:
            count+= self.right.nodeCount()
        return count
        
    #===========================================================================
    #self 노드를 root로 하는 이진 트리의 높이(height)을 계산 
    #반환값: 왼쪽의 서브트리의 height,오른쪽의 서브트리의 height 중 큰값 +1 반환
    def height(self):
        leftHeight = 0
        rightHeight = 0

        if self.left:
            leftHeight = self.left.height()

        if self.right:
            rightHeight = self.right.height()

        return max(leftHeight, rightHeight) + 1

        #교수님 버전
        # if self.left is None and self.right is None:
        #     return 1
        # if self.left is None:
        #     return 1 + self.right.height()
        # if self.right is None:
        #     return 1 + self.left.height()
        # return max(self.left.height(),self.right.height())+1
    #===========================================================================
    #주어진 노드를 루트로 하는 트리가 완전 이진 트리인지 아닌지 여부를 확인하여 True/False로 변환
    #2**n(높이(height)) 의 숫자로 비교하면 될듯 => 2**n의 값이 아닌경우
    #레벨 오더 순서로 방문하며 완전 이진 트리가 되지 않는 조건을 찾아 확인
    def isComplete(self):
        nodeCount = self.nodeCount()
        height = self.height()

        maxNode = (2 ** height) - 1

        return nodeCount <= maxNode
        #교수님 버전
        # queue = Queue()
        # queue.add(self)
        # danger = False

        # #queue가 empty가 될때 까지 반복한다
        # while not queue.isEmpty():
        #     node = queue.remove()

        #     if note.left: #왼쪽 자식 노드가 있으면 
        #         if danger is True: 
        #             return False #완전이진 트리 아님을 반환
        #         queue.add(node.left) #이전에 위험한 상황 (자식이 없는 노드 발생)이 없었으면 다음 방문을 위해 왼쪽 자식을 queue에 저장
        #     else:
        #         danger = True
        #     if node.right: #오른쪽 자식이 있다면
        #         if danger is True:
        #             return False
                
        #         queue.add(node.right)
        #     else:
        #         danger = True
            
        # return True
    #===========================================================================
    #주어진 노드를 루트로 하는 트리가 포화 이진트리인지 여부를 확인해 true /false
    #2**n(높이(height)) 의 숫자로 비교하면 될듯 => 2**n의 값과 같을때
    #True조건 노드의 개수가 2**height-1일때
    def isPefect(self):
        nodeCount = self.nodeCount()
        height = self.height()

        perfectNode = (2 ** height) - 1

        return nodeCount == perfectNode
          
    #===========================================================================
    
#===========================================================================
def countNodes(btree):
    if btree is None:
        return 0
    else:
        return 1 + countNodes(btree.left) +countNodes(btree.right)
#===========================================================================
    

#===========================================================================
# bt = BTree(200)
# childLeft = BTree(300)
# childRight = BTree(400)
# bt.left = childLeft
# bt.right = childRight

# print(f"기본 출력: {bt}")
# print(f"관계 출력: {childLeft.node()}")
#==
nodeA = BTree("A")
nodeB = BTree("B")
nodeC = BTree("C")
nodeD = BTree("D")
nodeE = BTree("E")
nodeF = BTree("F")
nodeG = BTree("G")
nodeH = BTree("H")
nodeI = BTree("I")
nodeJ = BTree("J")
nodeK = BTree("K")

nodeA.children(nodeB, nodeC)    #기준점 기준 자식 오른쪽 왼쪽 노드 지정 
nodeB.children(nodeD, nodeE)
nodeC.children(None, nodeG)
nodeD.children(nodeH, None)
nodeE.children(nodeJ, nodeK)

# print(nodeA.node()) #지정된 노드의 오른쪽,왼쪽 자식노드 출력
# print(nodeB.node())
# print(nodeC.node())
# print(nodeD.node())
# print(nodeE.node())

# nodeA.preOrder()    #전위순회 호출방식
# nodeA.inOrder()     #중위순회 호출방식
# nodeA.postOrder()   #후위순회 호출방식
# nodeA.levelOrder()  #레벨순회 호출방식
# print(nodeA.nodeCount()) #노드수 계산 호출방식
# print(countNodes(nodeA)) #노드수 계산 호출방식
# print(nodeC.height()) #노드수 계산 호출방식
# print(nodeD.height()) #노드수 계산 호출방식
print(nodeA.isComplete())
print(nodeA.isPefect())