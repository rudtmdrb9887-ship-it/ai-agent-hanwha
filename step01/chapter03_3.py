a = "큰따옴표"
b = '작은따옴표'
c = """여러 줄을        
그대로 담는다"""            #(""") 3개 효과는 줄을 바꿔도 문자열로 인식

print(a)
print(b)
print(c)

print("첫 줄\n둘째 줄\t탭")  #\n:줄바꿈, \t:탭



# ///////////////////////////////////////////////////////////////////////////////(문자열)

title = "제2조 (연차 휴가)"        # 0 1 2 3 4 5 6 7 8 9 10
                                 #-11-10-9-8-7-6-5-4-3-2-1
print(len(title))     # 글자 수          
print(title[0])       # 첫 글자
print(title[-1])      # (indexing)마지막 글자
print(title[0:3])     # 0번부터 3번 앞까지
print(title[4:])      # (slicing)4번부터 끝까지
                      # 파이썬 슬라이싱([start:end])에서 끝 인덱스(end)는 포함되지 않고 그 직전(end - 1)까지만 추출

# //////////////////////////////////////////////////////////////////////////(인덱스, 슬라이싱)
#function vs mthode : function이 class 안에 있으면 methode

user_input = "   연차는 며칠이야?   "

print("[" + user_input + "]")
print("[" + user_input.strip() + "]")       #.strip() 역할은 양 끝 공백을 제거하는 것이다

role = "User"
print(role.lower(), role.upper())
print(role.lower(), role.upper(), sep ="\n")  #sep ="\n" 해당 열 구분자로 문자열 나누기

# //////////////////////////////////////////////////////////////////////////(공백제거, 대소문자)

line = "입사 1년 이상 직원은 연 15일의 연차가 부여된다."

print("연차" in line)                   #T _ 문자열 내의의 연차라는 단어 T/F
print("출장" in line)                   #F
print(line.startswith("입사"))          #T _ 시작글의 "입사" 존재 
print(line.find("15일"))                #15 _ 15자리이후부터 
print(line.replace("15일", "20일"))     #15일 20일 바꾼 것이 아닌 새로운 문자를 만들어 새로운 저장소에 저장

#Replace 증명
a="15일"
b=line.replace("15일", "20일")          #replace의 경우 사이 공백 제거
print(id(a))
print(id(b))

#해당 단어 검색 후 단어 인덱스 판단 범위 제공 coding
target = "15일"
start_idx = line.find(target)
print(len(line))

if start_idx != -1:  # 문자열이 존재할 경우
    end_idx = start_idx + len(target)
    result = line[start_idx:end_idx]
    
    print(f"인덱스 범위: [{start_idx}:{end_idx}]")  
    #파이썬 슬라이싱([start:end])에서 끝 인덱스(end)는 포함되지 않고 그 직전(end - 1)까지만 추출되기
    #때문에 실제로는 3글자(15, 16, 17)만 가져옵니다.
    print(f"추출된 문자열: {result}")
else:
    print("찾는 문자열이 없습니다.")


# //////////////////////////////////////////////////////////////////////////(검색)

keywords = "연차, 출장, 보안, 교육"   # 하나의 문자열 따라서 14
print(len(keywords))   
words = keywords.split(", ")        # split 지점 지정_list 형태 저장
print(words)
print(len(words))                   # .split에 의해 index가 각 1개로 취급 (list_'x'... 4개)

keys = "연차, 출장, 보안"
words = keys.split(", ")
print(len(words))                   # .split에 의해 index가 각 1개로 취급 (list_'x'... 3개)

print(words[0])    
print(len(words[0]))                # 리스트에 있는 요소 판독
print(" / ".join(words))


# //////////////////////////////////////////////////////////////////////////(나누기, 결합)

name = "규정 도우미"
company = "에이랩"
days = 15

print(f"안녕하세요. {company}의 {name}입니다.")
print(f"연차는 {days}일, 반차로 쓰면 {days * 2}번이다.")


#중괄호 안에서 : 뒤에 모양을 지정할 수 있다.
cost = 0.9299999999999999
price = 1000000

print(f"비용: {cost:.2f}달러")          #소수점 2번쨰 자리까지(.2f)
print(f"교육비 한도: {price:,}원")
print(f"[{'user':>10}]")
print(f"[{'user':<10}]")

# ///////////////////////////////////////////////////////////( f-string — 값을 끼워 넣은 문장)


company = "에이랩"
name = "규정 도우미"

system_prompt = f"""너는 {company}의 {name}다.
아래 규칙을 지켜라.
1. 사내 규정에 있는 내용만 답한다.
2. 모르면 모른다고 답한다."""

print(system_prompt)

# ///////////////////////////////////////////////////////////f-string으로 시스템 프롬프트 만들기

text = "제 비밀번호는 abc123 입니다"
print(text.replace("abc123","******"))


header = "제3조 (출장)"
words = header.split(" ") 
strips = words[1].strip("( )") 
 # strip은 맨 끝에만 적용된다. 다만 데이터 형이 list형으로 동작되어 [제 3조][(출장)] 형태로 잡혀 오류가 발생
 # 따라서 리스트 특정 요소만 불어와 strip시켜 () 제거를 작동시킨다
number = words[0]
print(f"{number} / {strips}")


role = "assistant"
content = "입사 1년 이상이면 연 15일이다."
print(f"{role:>9}: {content}")
role = "user"
content = "연차는 며칠이야?"
print(f"{role:>9}: {content}")


# ///////////////////////////////////////////////////////////////////////////////(실습)