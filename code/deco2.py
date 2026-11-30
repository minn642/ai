def check(name):
    def decorator(func):
        def wrapper():
            print(f"{name}이(가) 함수를 호출합니다.")
            func()
            print("함수 끝")
        return wrapper
    return decorator

@check("홍길동")
def hello():
    print("안녕하세요!")

hello()