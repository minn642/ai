response = {
    "안녕":"안녕하세요!!",
    "배송":"배송 조회를 도와드리겠습니다.",
    "환불":"환불 신청을 도와드리겠습니다."
}

print(response.items())
#key를 모를때 key값과 value를 모두 확인하고자 할 경우
for key, value in response.items():
    print(key, value)