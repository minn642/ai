knowledge = {
    "반복문": {
        "keywords": ["반복문", "for문", "while문", "for", "while"],
        "definition": "반복문은 동일한 작업을 여러 번 실행할 때 사용하는 기능입니다.",
        "example": """for i in range(5):
    print(i)""",
        "explanation": "range(5)는 0부터 4까지 숫자를 생성합니다. 따라서 print(i)가 총 5번 실행됩니다."
    },

    "변수": {
        "keywords": ["변수", "데이터 저장"],
        "definition": "변수는 데이터를 저장하는 공간입니다.",
        "example": """a = 10
b = 20
result = a + b
print(result)""",
        "explanation": "a와 b에 각각 10과 20을 저장하고 두 값을 더한 결과를 result에 저장합니다."
    },

    "조건문": {
        "keywords": ["조건문", "if문", "if", "else"],
        "definition": "조건문은 특정 조건에 따라 프로그램의 실행 흐름을 결정합니다.",
        "example": """if a > b:
    print("a가 큽니다.")
else:
    print("b가 크거나 같습니다.")""",
        "explanation": "조건이 참이면 if 아래의 코드가 실행되고 거짓이면 else 아래의 코드가 실행됩니다."
    },

    "함수": {
        "keywords": ["함수", "def", "function"],
        "definition": "함수는 반복적으로 사용하는 코드를 하나의 이름으로 묶어 놓은 것입니다.",
        "example": """def add(a, b):
    return a + b

result = add(10, 20)
print(result)""",
        "explanation": "add 함수에 10과 20을 전달하면 두 값을 더한 결과인 30을 반환합니다."
    }
}
"""
print(knowledge["반복문"]["keywords"][0])
for word in knowledge["반복문"]["keywords"]:
    print(word)
print(knowledge["변수"]["definition"])
"""

print(knowledge.items())