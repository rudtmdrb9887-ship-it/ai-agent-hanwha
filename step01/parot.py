from app.storage import load_conversation, save_conversation

print("앵무새 챗봇입니다. ‘종료’를 입력하면 끝납니다.")
#conversation = [] # 빈리스트 선언(대화저장)
SESSION_ID = "me"
conversation = load_conversation(SESSION_ID)
banned = ["비밀번호", "주민번호", "계좌"]

while True: # 무한반복
# input() 사용자로부터 입력받기
# strip() 공백제거
# user_input변수에는 공백제거한 사용자가입력한 값이 저장
    user_input = input(":bust_in_silhouette: ").strip()

    if user_input == "종료":
        print("대화를 종료합니다.")
        break # while문 종료 -> while문 밖으로 나감
    if user_input == "기록":
        for m in conversation:
            print(f"   [{m['role']}] {m['content']}")
            continue
    if any(word in user_input for word in banned):
        print(":robot_face: 민감한 정보는 입력하지 마세요.")
        continue
    if not user_input: # 사용자가 빈값을 입력했을때
        continue # 다음반복으로 건너띄움

# 종료도 아니고, 빈값도 아니면
# 사용자입력값을 conversation리스트에 추가
conversation.append({"role": "user", "content": user_input})
reply = f"'{user_input}'라고 하셨네요."
# 앵무새(assistant) 역할로 reply를 conversation리스트에 추가
conversation.append({"role": "assistant", "content": reply})
save_conversation(SESSION_ID, conversation)
print(f":robot_face: {reply}")

print(f"총 메시지 수: {len(conversation)}")





# 도전 — step01/parrot.py
from app.conversation import Conversation, ConversationError

conv = Conversation.load("me")
print(f"이전 대화 {len(conv)}개를 불러왔다.")

while True:
    user_input = input("👤 ")
    if user_input.strip() == "종료":
        break
    try:
        conv.add("user", user_input)
    except ConversationError as e:
        print(f"🤖 {e}")
        continue
    reply = f"'{user_input.strip()}'라고 하셨네요."
    conv.add("assistant", reply)
    conv.save()
    print(f"🤖 {reply}")