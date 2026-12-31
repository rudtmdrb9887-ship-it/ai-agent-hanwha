#함수를 정의하고 호출할 수 있으며, 매개변수·기본값·반환값을 활용해 대화를 다루는 기능을 함수로 묶는다.

# 함수 정의
def greet():
    print("안녕하세요. 사내 규정 도우미입니다.")

# 함수 호출(실행)
greet()
greet()

#/////////////////////////////////////////////////////////////////////////////////(함수정의)

def make_message(role, content):                    ####(매개변수, 매개변수) role=role, content=content 호출
    return {"role": role, "content": content}

msg = make_message("user", "연차는 며칠이야?")          #msg는 return된 값의 결과인 dictionary를 저장 
print(msg)


result = print("hi")                            ##None이 나온다. print는 return이 없기 때문이다
print(result)

#return의 목적(실행한 곳으로 돌아간다) 1. 값을 가지고 돌아간다 2.그냥 돌아간다(함수 실행 중지) 

def add_message(conversation, role, content):
    conversation.append(make_message(role, content))                               #list안에 dictionary 제공 (make _message 함수 불러옴_첫줄)    
conversation = []                                                                  #list 제공
add_message(conversation, "system", "너는 사내 규정 도우미다.")
add_message(conversation, "user", "연차는 며칠이야?")
add_message(conversation, "assistant", "입사 1년 이상이면 연 15일이다.")
add_message(conversation, "user", "출장비 한도는?")
print(conversation)
print(len(conversation))

number=1
def add_number(number, value):
    number += value
add_number(number,1)
add_number(number,1)
add_number(number,1)
add_number(number,1)
print(number)                       #주소가 다른 곳에 저장 되기 때문에 실행하면 1이 나온다.


#/////////////////////////////////////////////////////////////////////////////////(매개변수와 반환값)

def last_messages(conversation, n=2):
    return conversation[-n:]

print(len(last_messages(conversation)))       # n을 안 주면 2
print(len(last_messages(conversation, 3)))    # 위치로 전달
print(last_messages(conversation, n=1))       # 이름으로 전달

#숫자를 입력받아서 합계를 리턴하는 함수
def total (*args):              ### *튜플 지정 요소, **dictionaly 지정 요소
    t=0
    for n in args:
        t += n
    return t

result = total(1,2,3,4,5)
print(result)


#converstion 
# [{'role': 'system', 'content': '너는 사내 규정 도우미다.'}, 
# {'role': 'user', 'content': '연차는 며칠이야?'},
#  {'role': 'assistant', 'content': '입사 1년 이상이면 연 15일이다.'}, 
# {'role': 'user', 'content': '출장비 한도는?'}]
def format_history(conversation, show_system=False):
    lines = []
    for m in conversation:
        if m["role"] == "system" and not show_system:
            continue
        lines.append(f"[{m['role']}] {m['content']}")
    return "\n".join(lines)

print(format_history(conversation))
print("---")
print(format_history(conversation, show_system=True))


#/////////////////////////////////////////////////////////////////////////////////(기본값 키워드 인자)


def count_by_role(conversation):
    user_count = 0
    assistant_count = 0
    for m in conversation:
        if m["role"] == "user":
            user_count += 1
        elif m["role"] == "assistant":
            assistant_count += 1
    return user_count, assistant_count

users, assistants = count_by_role(conversation)
print(users, assistants)
#/////////////////////////////////////////////////////////////////////////////////(여러값 돌려주기)

def contains_banned(text, banned=("비밀번호", "주민번호", "계좌")):
    return any(word in text for word in banned)

print(contains_banned("비밀번호 바꾸는 법"))
print(contains_banned("연차 신청 방법"))
print(contains_banned("메신저 전송", banned=["메신저"]))


#/////////////////////////////////////////////////////////////////////////////////(docstring)

total = 0
#전역 변수 global variable
def add_cost(cost):
    #지역 변수 local variable
    total = cost        # 함수 안에서 새로 만든 변수
    return total

add_cost(5)
print(total)

total = 0

def add_cost2(cost):
    global total
    total = cost

add_cost2(5)
print(total)

#//////////////////////////////////////////////////////////////////////////(변수의 범위) 
#데이터 주소가 같은 경우 글로벌 변수로 작용되고 주소가 다른 경우 지역변수로 작용한다 

def start_message(role, content, conversation=[]):                  #함수의 매개변수는 지역변수이다.
    conversation.append({"role": role, "content": content})
    return conversation

a = start_message("user", "첫 대화")
b = start_message("user", "새 대화")
print(b)


def start_message(role, content, conversation=None):
    if conversation is None:
        conversation = []
    conversation.append({"role": role, "content": content})
    return conversation

print(start_message("user", "첫 대화"))
print(start_message("user", "새 대화"))
 #//////////////////////////////////////////////////////////////////////기본값의 함정 — 리스트를 기본값으로 쓰지 않는다


#converstion 
# [{'role': 'system', 'content': '너는 사내 규정 도우미다.'}, 
# {'role': 'user', 'content': '연차는 며칠이야?'},
#  {'role': 'assistant', 'content': '입사 1년 이상이면 연 15일이다.'}, 
# {'role': 'user', 'content': '출장비 한도는?'}]
def format_history(conversation, show_system=False):
    lines = []
    for m in conversation:
        if m["role"] == "system" and not show_system:
            continue
        lines.append(f"[{m['role']}] {m['content']}")
    return "\n".join(lines)
# **기본** — 메시지 하나를 받아 올바른지 검사하는 `is_valid_message(message)`를 만든다. role이 `system`·`user`·`assistant` 중 하나이고, 
# content가 공백만으로 된 것이 아니면 `True`다.
# 기본
ALLOWED_ROLES = {"system", "user", "assistant"}

# def is_valid_message(message):
#     content = message.get("content")
#     return message.get("role") in ALLOWED_ROLES and isinstance(content, str) and bool(content.strip())

# print(is_valid_message({"role": "user", "content": "연차?"}))     # True
# print(is_valid_message({"role": "admin", "content": "연차?"}))    # False
# print(is_valid_message({"role": "user", "content": "   "}))        # False

def is_valid_message(message):
    # 1. role 검사: 허용된 역할 중 하나인지 확인
    valid_roles = ["system", "user", "assistant"]
    if message.get("role") not in valid_roles:
        return False

    # 2. content 검사: 공백이 아닌 문자가 하나라도 있는지 for문으로 확인
    content = message.get("content", "")
    has_non_space = False

    for text in content:
        if text != " " and text != "\t" and text != "\n":
            has_non_space = True
            return True
            
        else:
            return False
        
print(is_valid_message({"role": "user", "content": "안녕하세요"}))  # True
print(is_valid_message({"role": "system", "content": "     "}))  # False
print(is_valid_message({"role": "admin", "content": "테스트"}))  # False

#**확장** — `trim_history(conversation, max_messages=2)`를 만든다. system 메시지는 항상 남기고, 나머지는 최근 `max_messages`개만 
# 남긴 새 리스트를 돌려준다.
# 확장
# def trim_history(conversation, max_messages=2):
#     system = [m for m in conversation if m["role"] == "system"]
#     others = [m for m in conversation if m["role"] != "system"]
#     return system + others[-max_messages:]

# for m in trim_history(conversation):
#     print(m["role"], m["content"])



#**도전** — 텍스트의 토큰 수를 대략 `글자 수 // 2 + 1`로 계산하는 `estimate_tokens(text)`와, 대화 전체의 추정 토큰 합을 구하는
#  `total_tokens(conversation)`를 만든다.
# 도전
# def estimate_tokens(text):
#     return len(text) // 2 + 1

# def total_tokens(conversation):
#     return sum(estimate_tokens(m["content"]) for m in conversation)