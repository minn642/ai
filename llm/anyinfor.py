"""
result=any([False, True, False])
print(result)
"""
"""
question="파이썬 예제 코드를 작성해줘"
words=["파이썬", "코드", "작성"]
result=False #현재 상태는 찾지 않은 상태
i=0
for word in words:
    if word in question: #만약에 검색 단어가 질문에 포함되는가?
        result=True
        break
    i=i+1

print(i, result)
"""

#위의 코드를 간단하게 처리(any)
question="파이썬 예제 코드를 작성해줘"
words=["파이썬", "코드", "작성"]
if any(word in question for word in words):
    print("관련 질문이 있습니다.")
else:
    print("관련 질문이 없습니다.")
    