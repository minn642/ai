OPRN_API_KEY="sk-proj-xxxxxx"
from openai import OpenAI
#키를 이용하여 접속 = 아이디, 비번, 접속주소
client=OpenAI(api_key=OPRN_API_KEY)
#접속 후에 사용할 객체 생성하고 질문(입력값) 주기
response=client.responses.create(
    model= "GPT-4o-mini", input= "오늘의 주가지수만 10자내외로 알려줘"
)
print (response)
print (response.output_text)