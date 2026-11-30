from types import SimpleNamespace

response = SimpleNamespace(
    id="resp_xxxxxxxxxx",
    model="gpt-4o-mini-2024-07-18",
    status="completed",
    output_text="오늘의 주가지수는 2,500포인트입니다.",
    usage=SimpleNamespace(
        input_tokens=21,
        output_tokens=15,
        total_tokens=36
    )
)
print(response.id)
print(response.usage.input_tokens)