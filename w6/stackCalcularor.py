from Stack import *
from Queue import *

# ------------------------------------------------
# 문자열 수식을 토큰 리스트로 변환
def toTokens(strInfix):
    chList = list(strInfix)
    ops = "+-*/(){}[]"
    nums = "0123456789."
    tokenList = []
    numberToken = ""

    while chList:
        ch = chList.pop(0)

        if ch in ops:
            tokenList.append(ch)

        elif ch in nums:
            numberToken += ch

            while chList:
                if chList[0] in nums:
                    numberToken += chList.pop(0)
                else:
                    break

            tokenList.append(float(numberToken))
            numberToken = ""

        else:
            continue

    return tokenList


# ------------------------------------------------
# 중위 표기법 → 후위 표기법
def infix2postfix(lstInfix):
    stack = Stack()
    queue = Queue()

    priority = {
        "+": 2,
        "-": 2,
        "*": 3,
        "/": 3,
        "(": 1
    }

    while lstInfix:
        token = lstInfix.pop(0)

        if type(token) == float:
            queue.add(token)

        elif token == "(":
            stack.push(token)

        elif token == ")":
            while not stack.isEmpty() and stack.peek() != "(":
                queue.add(stack.pop())

            # 왼쪽 괄호는 출력하지 않고 제거
            if not stack.isEmpty():
                stack.pop()

        else:
            while not stack.isEmpty():
                if priority[stack.peek()] >= priority[token]:
                    queue.add(stack.pop())
                else:
                    break

            stack.push(token)

    while not stack.isEmpty():
        queue.add(stack.pop())

    return queue


# ------------------------------------------------
# 후위 표기법 계산
def stackCalculator(queue):
    stack = Stack()

    while not queue.isEmpty():
        token = queue.remove()

        if type(token) == float:
            stack.push(token)

        else:
            num2 = stack.pop()
            num1 = stack.pop()

            if token == "+":
                stack.push(num1 + num2)
            elif token == "-":
                stack.push(num1 - num2)
            elif token == "*":
                stack.push(num1 * num2)
            elif token == "/":
                stack.push(num1 / num2)

    return stack.pop()


# ------------------------------------------------
# 실행 부분
tokens = toTokens("23.3+(34*123)/456.433313*100")
print("토큰 리스트:")
print(tokens)

queue = infix2postfix(tokens)

result = stackCalculator(queue)
print("계산 결과:")
print(result)