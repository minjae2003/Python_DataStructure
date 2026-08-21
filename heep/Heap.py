import random

class HeapEmty(Exception):
    pass
#==============================================================
#이진 힙(Binary Heap)
#이진 힙의 조건 : 완전 이진 트리이면서 부모노드의 우선 순위가 자식보다 높은 트리
#=======================================================================================
class BHeap:
    def __init__(self,array): #초기값은 파이썬 리스트(배열)로 설정한다.
        self.a = array
        self.N=len(array) -1 #배열의 항목 수( 첫칸(index=0)은 항목을 저장한다)
#=======================================================================================
    #index i의 노드의 위치(우선 순위조건에 맞는 위치에 맞는 위치)를 찾아 내려가는 연산
    def downHeap(self, i):
        while 2*i <= self.N:        #노드i의 자식 노드가 있으면 다음 내용을 처리한다
            k =2*i                  #노드i의 왼쪽 자식 인덱스확인
            if k < self.N and self.a[k]>self.a[k+1]:#노드의 i의 오른쪽 자식의 우선 순위가 높으면
                k+=1    #우선순위 승자를 오른쪽으로 k값 변경
            if self.a[i] < self.a[k] : # 자식 승자(k)보다 부모(i)의 우선 순위가 높으면 
                break #downHeap을 중단
            #자식(k)이 부모(i)보다 우선 순위가 높으므로 위치를 바꾼다
            self.a[i], self.a[k] = self.a[k], self.a[i]
            i = k       #downHeap을 계속한다.
    #=======================================================================================
    #노드 j의 위치를 찾기 위해 위로 올라가며 필요할때 부모와 위치를 맞 바꾼다.
    def upHeap(self,j):
        while j > 1 and self.a[j//2] > self.a[j]: #노드 j가 부모(j//2)보다 우선 순위가 높으면
            self.a[j], self.a[j//2]= self.a[j//2],self.a[j] #위치를 서로 바꾼다
            j = j//2
    #=======================================================================================
    #초기에 주어진 배열에 self.a의 상태를 최소합으로 재 구성한다
    def createHeap(self):
        for i in range(self.N//2, 0, -1):
            self.downHeap(i)
    #=======================================================================================
    #완성된 현재 상태의 heap에 새로운 값을 추가
    def insert(self, value):
        self.N+=1   #항목이 1개 추가되므로 N값 1증가
        self.a.append(value) #항목을 eIf.a에 추가
        self.upHeap(self.N) #항목의  우선 순위를 고려한 위치 선정

    #=======================================================================================
    #우선 순위가 가장 높은 항목을 heap에서 가져온다. (가져온 항목은 heap에서 삭제함)
    def pop(self):
        if self.N ==0:# heap이 비어있으면
            raise HeapEmty("Heap Empty!!")
        returnItem = self.a[i]# 삭제될 항목이므로 미리 백업을 받아둔다
        #완전 
        self.a[1], self.a[-1] = self.a[-1], self.a[1]
        self.N-=1
        del self.a[-1]
        self.downHeap(1)
        return returnItem
    #=======================================================================================

#=======================================================================================
lst = [None] 
random.seed(528)
for i in range(10): 
    lst.append(random.randint(1, 100))
heap = BHeap(lst)
print(heap.a)
# heap.downHeap(1) #downHeap 실행
# print(heap.a)
# heap.upHeap(heap.N) #upHeap 실행
# print(heap.a)
heap.createHeap() #upHeap 실행
print(heap.a)
heap.insert(5)
print(heap.a)
print("heap.pop() : ", heap.pop)
print(heap.a)
#=======================================================================================


