#function 
#정의 순서(위치 매개 > 기본값 > args)
#-------------매개변수---------------------------
def myAdd(a,b):
    c=a+b
    return c
#----------------------------------------
def sayHello(name = "이순신"):
    """
        sayHello(name)에
        name 인사 대상자 이름
    """
    print(f"안녕하세요 {name}님.")
#----------------------------------------
def htmlCode(tag = "p",text = "필요 내용",classValue = "class 속성값"):
    """
        <tag class = "classValue">text</tag>
    """
    return  f"<{tag} class = '{classValue}'>{text}</{tag}>"
#------------ 가변 매개 변수----------------------------
def sumAll(*vals):
    s = 0
    for item in vals:
        s += item
    return s
#---------------가변 키워드 매개 변수-------------------------
def intro(**info):
    for key in info:
     print(f"[{key}]: {info[key]}")
#----------------위치 전용 매개 변수------------------------
def mySub(a,b,/):
    return a-b

#----------------키워드 전용 매개 변수------------------------
def mySub2(*,a,b):
    return a+b

#-----------------혼합 매개 변수-----------------------

#----------------------------------------

# print(f"3+5 = {myAdd(3,5)}")
# sayHello("홍길동")
# sayHello()
# print(htmlCode("div","Python Programmin", "title"))
# print(htmlCode())
# print(htmlCode(tag ="div",classValue="ac",text="Python Programmin" ))
# print(sumAll(2,3))
# print(sumAll(2,3,100,34,65))
# intro(name= "홍길동", age= "20")
# intro(age= "25", name ="dltns", nation = "Korea" )
mySub(3,2)
mySub2(3,2)