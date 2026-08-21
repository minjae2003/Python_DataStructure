#===================================================
#이중연결 리스트를 이용해 스택(stack)클래스 정의
#===================================================
from DList import*

class StackUnderFlow(Exception):
    pass
class Stack(DList):#DLiSt를 상속 받아 정의
    #스택에 새항목을 추가하는 연산
    def push(self, value):
        self.insertFront(value)
    def pop(self):
        if self.isEmpty():
            raise StackUnderFlow("Stack Empty!!")
        else:
            returnValue = self.head.data
            self.remove(self.head)
            return returnValue
    

    #스택의 맨위에 있는 (top) 항목의 값을 읽어만 오는 (제거하지않음)연산
    def peek(self):
        if self.isEmpty():
            raise StackUnderFlow("Stack Empty!!")
        return self.head.data
#===================================================
#괄호 문자열(st)를 입력 받아 매칭이 제대로 되어있는지를 확인하고 결과를 반환
#사용 가능한 괄호: (), <>, {} 입력의 예 : "{<()>}" "{<()}"
def cheekParentheses(st):

    print(f"검사할 문자열:[{st}]")
    pleft = "(<{["
    pright = ")}>]"
    pairs = "()<>{}[]"
    stack = Stack()

    for ch in st:
        if ch in pleft:
            stack.push(ch)
        elif ch in pright:
            item = stack.pop()
            if (item+ch) in pairs:
                continue    
            else:
                print(f"매칭 오류 발생 :{item} {ch}")
                return False
        else: #괄호 문자가 아니면 무시하고
            
            continue #다음 문자로 이동
    
    if not stack.isEmpty():
        print("닫히지 않은 괄호가 남아있지 않습니다")
        stack.show()
        return False
    else:
        return True
    
#===================================================
# st = Stack()
# st.push(100)
# st.push(200)
# st.push(300)
# st.show()
# print(st.pop())
# st.show()
# print(st.peek())
# st.show()
# cheekParentheses("({<><>[]})")
