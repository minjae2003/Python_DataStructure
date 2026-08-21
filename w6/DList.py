# 이중 연결리스트(Doubly Linked List)
#----------------------------------------------------
class Node:
    def __init__(self, value):
        self.data = value
        self.next = None
        self.prev = None

    def __str__(self):
        return f"[{self.data}]"

#----------------------------------------------------
class DList:
    def __init__(self):
        self.head = None   # 리스트의 첫 노드
        self.tail = None   # 리스트의 마지막 노드
        self.count = 0

    
    #------------------------------------------------
    # 리스트의 현재 상태를 출력한다
    # head->[100]-[200]-None<-tail (2 nodes)
    def show(self):
        print("head->", end="")
        current = self.head

        if current is None:
            print("None<-tail (0 nodes)")
            return

        while current is not None:
            print(f"{current}-", end="")
            current = current.next

        print(f"<-tail ({self.count} nodes)")

    #------------------------------------------------
    # 리스트 맨 앞에 새 노드를 연결한다
    def insertFront(self, newData):
        newNode = newData if isinstance(newData, Node) else Node(newData)

        # 빈 리스트인 경우
        if self.count==0:
            self.append(newNode)
        else:
            newNode.next = self.head
            self.head.prev = newNode
            self.head = newNode
            self.count += 1

    #------------------------------------------------
    #리스트의 target 
    def insertAfter(self,targetData,newData): #
        #targetData를 노드로 표준화하기
        targetNode = targetData if isinstance(targetData, Node) else self.find(targetData)
        #newData를 노드로 표준화
        newNode = newData if isinstance(newData,Node)else Node(newData)
        #정상적인 삽입이 불가능한 조건 먼저 정리
        if targetNode is None or newNode is None:
            return
        #targetNode가 마지막 노드인 경우부터 처리
        if targetNode is self.tail:
            self.append(newNode)
        else:
            newNode.next=targetNode.next
            newNode.prev= targetNode
            targetNode.next.prev = newNode
            targetNode.next = newNode
            self.count+=1

    #------------------------------------------------
    # 리스트의 targetData 앞에 newData를 삽입
    def insertBefore(self, targetData, newData):
        #targetData를 노드로 표준화하기
        targetNode = targetData if isinstance(targetData, Node) else self.find(targetData)
        #newData를 노드로 표준화
        newNode = newData if isinstance(newData,Node)else Node(newData)
        #정상적인 삽입이 불가능한 조건 먼저 정리
        if targetNode is None or newNode is None:
            return
        
        #=================================================
        if self.head is targetNode:
            self.insertFront(newNode)
        else:
            newNode.prev = targetNode.prev
            newNode.next = targetNode
            targetNode.prev.next = newNode
            targetNode.prev = newNode
            self.count+=1
    #------------------------------------------------
    #리스트에서 특정값(value)을 가진 노드를 찾아 반환한다(없으면 None 반환)
    def find(self, value):
        current = self.head

        while current:
            if current.data == value:
                return current
            current = current.next
        return None
    #------------------------------------------------
    # 리스트 맨 뒤에 새 노드를 연결한다
    def append(self, newData):
        newNode = newData if isinstance(newData, Node) else Node(newData)

        # 빈 리스트인 경우
        if self.head is None:
            self.head = newNode
            self.tail = newNode
        else:
            self.tail.next = newNode
            newNode.prev = self.tail
            self.tail = newNode

        self.count += 1
    #------------------------------------------------
    #리스트에서 특정 값을 가진 노드를 삭제한다 (반환값없음)
    #해당노드(첫번째 발견된 노드 또는 지정된 노드)삭제한다 . 같은값을 가진 여러개의 노드를 모두 삭제 않음
    def remove(self, targetData):
        #targetData를 노드로 표준화하기
        targetNode = targetData if isinstance(targetData, Node) else self.find(targetData)

        if targetNode is None: #targetNode가 없을때
            return
        if self.count == 1: #유일하게 하나 있는 노드가 삭제 대상인 경우
            self.head = None
            self.tail= None
        elif self.head is targetNode: #2개 이상의 노드를 가진 리스트에서 head가 삭제 대상인 경우
            self.head = targetNode.next
            targetNode.next.prev = None
        elif self.tail is targetNode: #리스트에서 tail이 삭제 대상인 경우
            self.tail = targetNode.prev
            targetNode.prev.next = None
        else:
            targetNode.prev.next = targetNode.next
            targetNode.next.prev = targetNode.prev
        self.count-=1
        del targetNode

        

    #------------------------------------------------
    #리스트를 정렬 상태로 유지하면서 새값(또는 노드)를 추가
    #기존의 리스트는 오름차순으로 정렬되어 있다는 가정함.
    def insertSorted(self, value):
        current = self.head
        while current is not None:
            if value > current.data: #value보다 크거나 같은 값을 가진 노드를 찾아서
                current = current.next #다음 노드로 이동한다
            else: #value를 삽입할 target을 찾음
                self.insertBefore(current, value)
                return
        self.append(value)

    #------------------------------------------------
    #현재의 리스트를 정렬한 새리스트를 반환
    def sort(self):
        returnList = DList()
        current = self.head
        while current:
            returnList.insertSorted(current.data)
            current = current.next
        return returnList
    #------------------------------------------------
    #리스트의 연결 순서를 반대로 연결한 새리스트 반환
    def reverse(self):
        returnList = DList()
        current = self.head
        while current:
            returnList.insertFront(current.data)
            current = current.next
        return returnList
    #------------------------------------------------
    def isEmpty(self):
        if self.count==0:
            return True
        return False

#----------------------------------------------------
# dlist = DList()
# dlist.show()

# dlist.insertFront(100)
# dlist.show()

# dlist.append(200)
# dlist.show()

# print(dlist.find(100)) #원하는 노드값 검색

# print(dlist.find(1200))

# dlist.insertFront(50)
# dlist.show()

# dlist.insertBefore(100,500)#원하는 위치에 앞에 노드 삽입 
# dlist.show()
# dlist.insertBefore(50,1500)
# dlist.show()

# dlist.insertAfter(200,500)  #원하는 위치에 뒤에 노드 삽입 
# dlist.show()
# dlist.insertAfter(100,300)
# dlist.show()

# dlist.remove(dlist.find(500)) #원하는 값 삭제
# dlist.show()
# dlist.remove(dlist.find(50))
# dlist.show()
# dlist.remove(dlist.find(200000))
# dlist.show()

# dlist.insertSorted(100)
# dlist.insertSorted(50)
# dlist.insertSorted(200)
# dlist.insertSorted(400)
# dlist.insertSorted(300)
# dlist.show()

# dlist.append(100)
# dlist.append(50)
# dlist.append(200)
# dlist.append(400)
# dlist.append(300)
# dlist.show()
# dlist.reverse()
# dlist.show()
# sorted_list = dlist.sort()
# sorted_list.show()


#----------------------------------------------------