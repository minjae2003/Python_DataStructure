#----------------------------------------------------------
class Node: #데이터 1개와 다음 노드의 참조를 저장하는 객체
    def __init__(self,value):
        self.date = value #date 공간에 value 저장 (실제 값을 저장하는 영역 = 데이터 저장)
        self.next = None  #다음 연결 노드 결정될떄까지 None (다음노드를 가리키는 참조저장 링크영역 = 다음노드 저장)
    
    def __str__(self): #print(node) 출력 형식 정의
        return f"{self.date}->" 
#----------------------------------------------------------
class SList: #여러 개의 노드를 연결해서 하나의 연결리스트로 관리하는 객체
    def __init__(self):
        #초기값 설정
        self.head = None #단순 연결 리스트 생성 초기에는 노드가 없으므로 head -> None # 첫번째 노드를 가리키는 참조
        self.count = 0 #리스트의 초기 노드수 0 (현재 노드 개수 )
    
    #----------------------------------------------------------
    def __len__(self): #내장 함수 len() 연결
        return self.count 
    #----------------------------------------------------------
    #리스트에 마지막에 새 리스트 생성
    def append(self, newData): #맨뒤에 새 노드 추가하는 객체
        # if isinstance(newData, Node): 
        #     newNode =newData #append(100)추가, 노드 그대로 추가
        # else:
        #     newNode = Node(newData) #append(Node(100))추가, 이미 만들어진 노드 추가
        # #----------------------위에 참거짓식 요약버전------------------------------------
        newNode = newData if isinstance(newData, Node)else Node(newData)
        #----------------------------------------------------------
        if self.head is None: #리스트가 비어 있으면 (지금 추가하려는 newNode가 첫 노드가 됨)
            self.head = newNode #리스트의 head는 newNode를 가르킨다.
            self.count = 1
        else:
            current = self.head
            while current.next is not None: #current 뒤에 이어지는 다른 노드가 있다면,
                current = current.next  #current는 다움 이어지는 다른 노드로 이동
            #while이 끝나면 current가 마지막 노드를 가르키게 됨
            current.next = newNode #current 뒤에 이어 붙이기
            self.count+=1
    #----------------------------------------------------------
    def insertFront(self, newNode): #맨앞에 새노드 추가
        if self.head is None: #리스트가 비어 있으면 (지금 추가하려는 newNode가 첫 노드가 됨)
            self.head = newNode #리스트의 head는 newNode를 가르킨다. 그리고 head를 새 노드로 변경해야 기존 리스트 유지됨
            self.count = 1
        else: #리스트에 노드가 하나 이상 연결되어 있을 경우
            newNode.next = self.head #newNode가 기존 리스트에 첫 노드로 연결된다
            self.head = newNode #리스트의 head 속성을 newNode로 갱신한다
            self.count +=1
    #----------------------------------------------------------
    #리스트의 지정된 위치(노드, 데이터)앞에 새노드(노드, 데이터) 삽입
    def insertBefore(self,targetData, newData) :
        #targetData를 노드로 표준화하기
        targetNode = targetData if isinstance(targetData, Node) else self.find(targetData)
        #newData를 노드로 표준화
        newNode = newData if isinstance(newData,Node)else Node(newData)
        #-----------------------------------------------------------------------------
        #정상적인 삽입이 불가능한 조건 먼저 정리
        #-----------------------------------------------------------------------------
        if targetNode is None or newNode is None:
            return
        #-----------------------------------------------------------------------------
        #targetNode와 newNode가 모두 None이 아닌 정상 노드인 상황에 나머지 내용구현
        #-----------------------------------------------------------------------------
       
        previous = None
        current = self.head
        while current is not targetNode:
            previous= current
            current =current.next
        if previous is None: #targetnode가 첫 노드인 경우
            newNode.next = self.head
            self.head = newNode
        else:
            newNode.next = current
            previous.next = newNode
        
        self.count+=1
    #----------------------------------------------------------
    def show(self): #리스트를 처음부터 끝까지 순회하면서 내용을 출력
        print("head->",end="")
        
        #리스트의 첫 노드부터 차례대로 
        current = self.head #current를 head로 시작함
        while current is not None: #current에 None이 나올때까지 반복
            print(current, end="")
            current = current.next # 다음 노드로 이동
        print (f"None({self.count} nodes)")

    #----------------------------------------------------------
    #주어진 값을 가진 노드가 리스트에 있는지 확인
    #있으면 해당 노드를 반환, 없으면 Node 반환
    def find(self, value):
        current = self.head # 첫 노드부터 시작
        
        while current is not None:#현재 노드가 정상 노드이면
            if current.date == value: #현재 노드가 찾는 노드와 일치하는지 검사
                return current       #현재 노드 반환
            current = current.next  # 다음 노드로 이동
        
        return None  # 모든 노드를 돌았는데 없다면 없다는 의미로 None 반환
    #----------------------------------------------------------
    def pop(self):
        #마지막 노드 찾는다
        previous = None
        current = self.head

        while current: #None이 아닌 정상노드이면
            if current.next is None: #current 노드가 마지막이면 
                if previous is None: #current 노드가 head인 경우(노드가 1개 뿐인 경우)
                    self.head = None
                else:
                    previous.next = None

                self.count -= 1
                return current.date
            else:
                previous = current
                current= current.next
        #비어 있을 리스트인 경우 여기 도달
        return None
    #----------------------------------------------------------
    #특정 노드를 지정하여 리스트에서 삭제한다
    #반환값 : 리스트에서 삭제된 노드를 반환
    def remove(self, targetData):
        #삭제대상(targetNode)가 None인 경우
        if isinstance(targetData, Node):
            targetNode = targetData
        else:
            targetNode = self.find(targetData)
        
        if targetNode is None:
            return None
        
        current = self.head
        previous =None #previous는 current의 작전의 방문 노드 (초기값 None)

        while current is not targetNode:
            previous = current
            current = current.next
        
        if previous is None:
            self.head = targetNode.next
            # self.head = self.head.next #윗줄과 같은 처리를 함
        else:
            previous.next = current.next
            # previous.next = targetNode.next #웟 줄과 같은 처리 함
        current.next
        self.count-=1
        return current
    #----------------------------------------------------------
#----------------------------------------------------------

#----------------------------------------------------------
n1 = Node(100) #100을 저장한 노드 생성
print(n1)

slist = SList() #비어있는 리스트 생성
# slist.show()
# slist.insertFront(n1)
# slist.show()
slist.insertFront(Node(200))
slist.insertFront(Node(300))
slist.insertFront(Node(400))
slist.insertFront(Node(500))
# slist.show()
# print(slist.count)
# print(len(slist))
# slist.append(100)
# slist.append(Node(200))
# slist.append(300)
# slist.append(Node(400))
# slist.show()
# print(slist.find(600))
# print(slist.find(100))
# print(slist.find(300))
# print(slist.find(400))
# slist.show()
# slist.remove(slist.find(200))
# slist.remove(slist.find(300))
# slist.pop()
# slist.show()
# slist.pop()
# slist.show()
slist.insertBefore(200,700)
slist.show()
slist.insertBefore(300,800)
slist.show()
slist.insertBefore(500,900)
slist.show()