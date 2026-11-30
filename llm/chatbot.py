##LLM을 활용하지 않고 챗봇 만들기
# 1. 지식 데이터
# --------------------------------
import json
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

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

# --------------------------------
# 2. 질문에서 주제 찾기
# --------------------------------

def find_subject(question):

    question = question.lower()

    for subject, data in knowledge.items():

        for keyword in data["keywords"]:

            if keyword.lower() in question:
                return subject

    return None

# --------------------------------
# 3. 질문 의도 분석
# --------------------------------

def find_intent(question):

    if any(word in question for word in ["예제", "코드", "작성"]):
        return "example"

    if any(word in question for word in ["원리", "동작", "어떻게"]):
        return "explanation"

    if any(word in question for word in ["뜻", "정의", "의미"]):
        return "definition"

    return "all"

# --------------------------------
# 4. 답변 생성
# --------------------------------

def make_answer(question):

    subject = find_subject(question)

    if subject is None:
        return "죄송합니다. 해당 질문에 대한 자료가 없습니다."

    data = knowledge[subject]

    intent = find_intent(question)

    answer = f"{subject}에 대해 설명하겠습니다.\n\n"

    if intent in ["definition", "all"]:
        answer += "[개념 설명]\n"
        answer += data["definition"] + "\n\n"

    if intent in ["example", "all"]:
        answer += "[예제 코드]\n"
        answer += data["example"] + "\n\n"

    if intent in ["explanation", "all"]:
        answer += "[동작 원리]\n"
        answer += data["explanation"] + "\n\n"

    answer += "이해가 되셨나요?"

    return answer

# --------------------------------
# 5. HTTP 서버
# --------------------------------

class Handler(BaseHTTPRequestHandler):

    def do_GET(self):

        html = """
        <!DOCTYPE html>
        <html lang="ko">

        <head>
            <meta charset="UTF-8">
            <title>스트리밍 챗봇</title>

            <style>
                body {
                    font-family: Arial;
                    background: #f1f5f9;
                    padding: 40px;
                }

                .container {
                    max-width: 700px;
                    margin: auto;
                    background: white;
                    padding: 30px;
                    border-radius: 15px;
                }

                input {
                    width: 75%;
                    padding: 12px;
                }

                button {
                    padding: 12px 20px;
                    background: #2563eb;
                    color: white;
                    border: none;
                    cursor: pointer;
                }

                #answer {
                    margin-top: 25px;
                    padding: 20px;
                    background: #f8fafc;
                    white-space: pre-wrap;
                    line-height: 1.7;
                    min-height: 100px;
                }
            </style>

        </head>

        <body>

        <div class="container">

            <h2>🤖 스트리밍 AI 챗봇</h2>

            <input id="question"
                   placeholder="예: 반복문에 대해 알려줘">

            <button onclick="sendQuestion()">질문하기</button>

            <div id="answer">답변이 여기에 표시됩니다.</div>

        </div>

        <script>

        async function sendQuestion() {

            const question =
                document.getElementById("question").value;

            const answer =
                document.getElementById("answer");

            answer.textContent = "";

            // 서버에 질문 전달
            const response = await fetch("/chat", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    question: question
                })
            });

            // 스트리밍 데이터 읽기
            const reader = response.body.getReader();

            const decoder = new TextDecoder("utf-8");

            while (true) {

                const { done, value } = await reader.read();

                if (done) break;

                const text = decoder.decode(value, {
                    stream: true
                });

                answer.textContent += text;
            }

            // 마지막에 남은 디코딩 데이터 처리
            answer.textContent += decoder.decode();

        }

        </script>

        </body>
        </html>
        """

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()

        self.wfile.write(html.encode("utf-8"))

    # --------------------------------
    # 6. 스트리밍 응답
    # --------------------------------

    def do_POST(self):

        if urlparse(self.path).path != "/chat":
            self.send_error(404)
            return

        length = int(self.headers.get("Content-Length", 0))

        body = self.rfile.read(length)

        data = json.loads(body.decode("utf-8"))

        question = data.get("question", "")

        answer = make_answer(question)

        # 스트리밍 헤더
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Cache-Control", "no-cache")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()

        # 답변을 일정 단위로 나누어 전송
        try:

            for i in range(0, len(answer), 3):

                chunk = answer[i:i+3]

                self.wfile.write(chunk.encode("utf-8"))

                self.wfile.flush()

                time.sleep(0.05) #시간지연

        except (BrokenPipeError, ConnectionResetError):
            pass

# --------------------------------
# 7. 서버 실행
# --------------------------------

server = ThreadingHTTPServer(
    ("0.0.0.0", 8000),
    Handler
)

print("스트리밍 챗봇 서버 실행")
print("http://localhost:8000")

server.serve_forever()