#def check(func):
#    def wrapper():
#        print("함수 시작")
#        func()
#        print("함수 끝")
#        return wrapper
#@check     #같이 실행
#def hello():
#    print("안녕하세요!")


#hello()


def check(func):
    def wrapper():
        print("함수 시작")
        func()
        print("함수 끝")

    return wrapper


@check
def hello():
    print("안녕하세요!")


hello()
