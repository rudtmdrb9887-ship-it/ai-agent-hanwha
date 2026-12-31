# step01/prepare_data.py
from pathlib import Path

Path("data").mkdir(exist_ok=True)
print("data 폴더 준비 완료")

with open("data/regulations.txt", "r", encoding="utf-8") as f:
    text = f.read()

print(type(text))
print(len(text))
print(text.splitlines()[0])

with open("data/regulations.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()                                               #23줄

print(len(lines))
print(repr(lines[2]))                                                   #representation:그대로 보여준다. 이는 (\n)을 보여주는 근거


with open("data/regulations.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if "연차" in line:
            print(line)

with open("data/regulations.txt", "r", encoding="utf-8") as f:
    titles = [line.strip() for line in f if line.startswith("제") and "조 (" in line]

print(titles)

with open("data/chat.log", "w", encoding="utf-8") as f:         #w: 쓰기 /내용을 지우고 새로 쓴다
    f.write("[09:30] user: 연차는 며칠이야?\n")

with open("data/chat.log", "a", encoding="utf-8") as f:         #a(appeand): 추가
    f.write("[09:30] assistant: 연 15일이다.\n")

with open("data/chat.log", "r", encoding="utf-8") as f:         #r(read): 읽기
    print(f.read())



import json

conversation = [
    {"role": "user", "content": "연차는 며칠이야?"},
    {"role": "assistant", "content": "입사 1년 이상이면 연 15일이다."},
]

s = json.dumps(conversation)            # 파이썬 객체 → JSON 파일에 직접 쓰기
print(type(s))
print(s)
print(json.dumps(conversation, ensure_ascii=False, indent=2)) #2는 줄바꿈 표시

#?/////////////////////////////////////////////////////////////////////////////////////////////////


data = json.loads('{"role": "user", "content": "출장비 한도는?", "count": 3, "ok": true, "memo": null}')
print(type(data))
print(data)
#JSON은 **큰따옴표만** 허용한다. 파이썬 딕셔너리를 `print()`한 모양(`{'role': 'user'}`)을 그대로 `loads`하면 에러가 난다.

with open("data/conversation.json", "w", encoding="utf-8") as f:
    json.dump(conversation, f, ensure_ascii=False, indent=2)

with open("data/conversation.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)                                           # load:json 형태를 파이썬 값으로 바꿀때 이용한다

print(type(loaded), len(loaded))
print(loaded[-1]["content"])
print(loaded)
print(conversation)
print(loaded == conversation)


#////////////////////////////////////////////////////////////////////////////////////////////////

from pathlib import Path

p = Path("data") / "conversations" / "user01.json"
print(p)
print(p.name, p.stem, p.suffix)
print(p.parent)
print(p.exists())
print(Path("data/regulations.txt").exists())


#///////////////////////////////////////////////////////////////////////////////////////////////

def search_regulations(keyword, path="data/regulations.txt"):
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if keyword in line]

for line in search_regulations("보안"):
    print(line)


# 확장
sections = {}                           #set과 혼란스러울 수 있지만, set은 함수 set()을 적용해야함
current = None
with open("data/regulations.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line.startswith("제") and "조 (" in line:            #startswith "제"로 시작하고 조 (가 있으면 해당 줄을 current 도입
            current = line
            sections[current] = []                              #빈 리스트에 도입
        elif line and current:
            sections[current].append(line)                      #line과 current가 있을 때, list 추가 따라서 제 1조(key),기본근무~(value)

for title, body in sections.items():                               #key value가 튜플로 나온다
    print(title, len(body))



