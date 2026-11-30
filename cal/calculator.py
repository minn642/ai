def add(x,y):
    return x + y

def sub(x,y):
    return x - y

def mul(x,y):
    return x * y

def div(x,y):
    if (y==0):
        return "0으로 나눌 수 없습니다."
    return x/y


class Calculator:
    def __init__(self):
        self.result = 0

    def calculate(self,a,b,operator):
        if operator == "+":
            return  add(a,b)
        if operator == "-":
            return  sub(a,b)
        if operator == "*":
            return  mul(a,b)
        if operator == "/":
            return  div(a,b)
        else:
            raise ValueError("Invalid operator")