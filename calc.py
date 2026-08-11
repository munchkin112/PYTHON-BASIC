# cals() 모듈 정의
def add(a, b) : # add 안 괄호에 정의하면 된다.2
    result = a + b #a와 b를 정의하기 위해서는 1
    return result

def multiply(a, b) :
    return a * b

def divide(a, b) :
    if b == 0 :
        raise ValueError
    return a / b

def subtrack(a, b) :
    return a - b