#걸러내고 반복하기 — 조건문·반복문·컴프리헨션(if-elif-else, for )
#제어문-조건문(if), 반복문(for, while)
#챗봇 basic principle

conversation = [
    {"role": "system", "content": "너는 사내 규정 도우미다."},
    {"role": "user", "content": "연차는 며칠이야?"},
    {"role": "assistant", "content": "입사 1년 이상이면 연 15일이다."},
    {"role": "user", "content": "출장비 한도는?"},
    {"role": "assistant", "content": "식비 30,000원, 숙박비 100,000원이다."},
]
 #////////////////////////////////////////////////////////////////////(Base information)

# message = conversation[1]

# if message["role"] == "user":
#     print("사용자 질문이다")

#Answer: 사용자 질문이다
 #////////////////////////////////////////////////////////////////////(Base form)

# role = "assistant"

# if role == "user":
#     prefix = "👤"
# elif role == "assistant":
#     prefix = "🤖"
# else:
#     prefix = "⚙️"

# print(prefix)

# if문의 작동은 위에서 아래로 실행되므로 위 구문에서 else 조건이 실행되었다면 나머지 else문은 실행되지 않는다 

 #////////////////////////////////////////////////////////////////////(modified form)

# user_input = "   "

# if not user_input.strip():                  #빈칸 공백 (빈 문자열)  T --> F 문자열이 없을 떄 실행
#     print("질문을 입력해 주세요.")
# else:
#     print("solution")

#//////////////////////////////////////////////////////////////////// (if_elif)

# for message in conversation:
#     print(message["role"], ":", message["content"])



#////////////////////////////////////////////////////////////////////(for base문)

# for i, message in enumerate(conversation):
#     print(i, message["role"])                       #i가 자동적으로 list index 순서를 받는다


#////////////////////////////////////////////////////////////////////(for enumerate문, 번호 출력)

for message in conversation:
    if message["role"] == "system":
        continue                      # 이번 차례는 건너뛴다
    if message["role"] == "user":
        print(f"👤 {message['content']}")
    else:
        print(f"🤖 {message['content']}")


banned = ["비밀번호", "주민번호", "계좌"]
text = "내 비밀번호를 바꾸고 싶어"

found = False
for word in banned:
    if word in text:
        found = True
        break                         # 더 볼 필요 없으니 멈춘다 (비밀번호라는 것을 받고 break로 멈춘다. 따라서 True)
print(found)


#////////////////////////////////////////////////////////////////////(건너뛰기와 멈추기)

for i in range(3):
    print(i)

for item in conversation[0]:
    print(item)                         #의 경우 key에 대한 정보를 출력시킨다.


#////////////////////////////////////////////////////////////////////
#목표치가 뭔지 모를때 while문 설정

# print("앵무새 챗봇입니다. '종료'를 입력하면 끝납니다.")
# conversation = []

# while True:
#     user_input = input("👤 ").strip()

#     if user_input == "종료":                                            #종료 응답에 경우에만 break 되며 len(conversation) 출력
#         print("대화를 종료합니다.")
#         break
#     if not user_input:
#         continue
#                                                   #종료 응답이 아닌 경우에는 계속 아래 user input에 데이터가 저장 하고 reply에도 적용되서 계속 진행
#     conversation.append({"role": "user", "content": user_input})
#     reply = f"'{user_input}'라고 하셨네요."
#     conversation.append({"role": "assistant", "content": reply})
#     print(f"🤖 {reply}")

# print(f"총 메시지 수: {len(conversation)}")


#///////////////////////////////////////////////////////////////////////////////////////(While문)



#1
questions = []
for m in conversation:
    if m["role"] == "user":
        questions.append(m["content"])
print(questions)

#2
questions = [
    m["content"]
    for m in conversation
    if m["role"] == "user"
]
print(questions)

lengths = [len(m["content"]) for m in conversation]     #변환만 하기
print(lengths)

banned = ["비밀번호", "주민번호", "계좌"]
text = "내 비밀번호를 바꾸고 싶어"
print(any(word in text for word in banned))     #하나라도 만족하는가 참이라면 참



#////////////////////////////////////////////////////////////////////반복문 한 줄로 작성하기

a = "1"
b = a
b = "1"
print(id(a),id(b))          # 값이 동일할 경우 동일 데이터 주소를 가지지만 값이 다를 경우 데이터 주소가 달라진다.(변수가 중요한 것이 아닌 데이터가 가르키는 주소가 중요)
print(a)

a = [1,2,3]
b = a                       # 주소값을 저장 list, dictionary, 튜플, class
print(id(a),id(b))
b[0]=4
print(a)                    #why?[4,2,3] --> 주소값이 a=b가 같음 따라서 데이터를 수정하면 a수정하면 b도 수정됨 

#//////////////////////////////////////////////////////////////////// 참조형 자료 

counts = {}
for m in conversation:
    counts[m["role"]] = counts.get(m["role"], 0) + 1    # 0은 초가값
print(counts)


#//////////////////////////////////////////////////////////////////// 개수 세기 — 딕셔너리 

#**기본** — `conversation`에서 assistant의 답변만 `🤖 답변` 형태로 출력한다.
questions = []
#all_question = ()
for m in conversation:
    if m["role"] == "assistant":
        questions.append(m["content"])

#all_questions.extend(questions)
print(f"🤖:\n" + "\n".join(questions))   #m["content"]는 리스트가 아니라 문자열(str)입니다.
#print(f"🤖:{all_questions}")


#**확장** — 컴프리헨션으로 content가 10글자 이상인 메시지의 role만 모은 리스트를 만든다.

long_roles = [m["role"] for m in conversation if len(m["content"]) >= 10]
print(long_roles)      # ['system', 'assistant', 'assistant']



#**도전** — 앵무새 챗봇(`step01/parrot.py`)을 개선한다. ① `기록`을 입력하면 지금까지의 대화를 보여 준다. ② 금칙어가 들어 있으면 대화에 저장하지 않고 경고만 출력한다.

banned = ["비밀번호", "주민번호", "계좌"]
conversation = []

while True:
    user_input = input("👤 ").strip()
    if user_input == "종료":
        break
    if user_input == "기록":
        for m in conversation:
            print(f"   [{m['role']}] {m['content']}")
        continue
    if any(word in user_input for word in banned):
        print("🤖 민감한 정보는 입력하지 마세요.")
        continue
    conversation.append({"role": "user", "content": user_input})
    reply = f"'{user_input}'라고 하셨네요."
    conversation.append({"role": "assistant", "content": reply})
    print(f"🤖 {reply}")