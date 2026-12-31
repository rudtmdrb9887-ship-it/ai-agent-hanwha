# step01/chat_utils.py
# 대문자표시는 상수처럼 취급하기위한 표시정도로 생각하자
ALLOWED_ROLES = {"system", "user", "assistant"}


def make_message(role, content):
   return {"role": role, "content": content}



def add_message(conversation, role, content):
    conversation.append(make_message(role, content))


def format_history(conversation, show_system=False):
    lines = []
    for m in conversation:
        if m["role"] == "system" and not show_system:
            continue
        lines.append(f"[{m['role']}] {m['content']}")
    return "\n".join(lines)


#print(f"chat_utils 모듈의 __name__: {__name__}")

if __name__ == "__main__":
    test = []
    add_message(test, "user", "테스트 메시지")
    print(format_history(test))



def is_valid_message(message):
    content = message.get("content")
    return message.get("role") in ALLOWED_ROLES and isinstance(content, str) and bool(content.strip())


def trim_history(conversation, max_messages=2):
    system = [m for m in conversation if m["role"] == "system"]
    others = [m for m in conversation if m["role"] != "system"]
    return system + others[-max_messages:]

# 확장 — step01/chapter07.py
Message = dict[str, str]
Conversation = list[Message]

def is_valid_message(message: Message) -> bool: ...
def trim_history(conversation: Conversation, max_messages: int = 2) -> Conversation: ...
def estimate_tokens(text: str) -> int: ...
def total_tokens(conversation: Conversation) -> int: ...
