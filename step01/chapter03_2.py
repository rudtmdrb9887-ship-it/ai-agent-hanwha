model = "gpt-6-luna"      # str   문자열
max_tokens = 500           # int   정수
temperature = 0.7          # float 실수
stream = False             # bool  참/거짓
reply = None               # None  값이 없음, ""값이 비움

print(type(model))
print(type(max_tokens))
print(type(temperature))
print(type(stream))
print(type(reply))
print(type(print))         # print라는 함수기능 프로토콜 의미

stream = "text" 
print(type(stream))        # 결과는 str
stream = bool(stream)
print(type(stream))        
# 결과는 bool = bool은 결과가 있으면 True(" ",n...etc), 없으면 False(None,"",0...etc)


model = 40                  #python의 경우 변수에 새로운 타입이 도입되어도 객체가 변경된다.(Dynamic typing)
print(type(model))

# ///////////////////////////////////////////////////////////////////////////////(문자열)

user_input = "15"

print(user_input + "1")       # 문자열 + 문자열 = 이어 붙이기
print(int(user_input) + 1)    # 정수 + 정수 = 덧셈
print(str(15) + "일")         # 정수를 문자열로
print(float("0.7"))           # 문자열을 실수로 

total_days = 38
print(total_days // 7)                   # 소수 다 나온다
print(total_days // 7, total_days % 7)   # 38일은 몇 주 며칠? 5(//: 몫만)...3(%)
print(10 / 4, 10 // 4, 2 ** 10)          # ** is power note

# python은 문자열에 *하면 반복이 가능하다.

input_tokens = 1200     # 보낸 토큰
output_tokens = 350     # 받은 토큰
price_per_1k = 0.6      # 1,000 토큰당 가격 (가상)

cost = (input_tokens + output_tokens) / 1000 * price_per_1k
print(cost)
print(round(cost, 4))               # round is (n-1)자리 이후 반올림

# ///////////////////////////////////////////////////////////////////////////////(사칙)

role = "user"
years = 2
is_admin = False

print(years >= 1)
print(years == 1)
print(role == "user")
print(years >= 1 and not is_admin)              #and는 A=B(T)이다, not B면 True가 False된다.
print(role == "user" or role == "assistant")


# ///////////////////////////////////////////////////////////////////////////////(비교_논리)

count = 0
count += 1      # count = count + 1 과 같다
count += 1
print(count)

# ///////////////////////////////////////////////////////////////////////////////(대입 할당)

#실습
# **기본** — 규정 제2조에 따르면 입사 1년 미만 직원은 매월 1일의 연차가 생긴다.
# `join_months = 8`일 때 발생한 연차 일수를 변수 `leave_days`에 담아 출력한다.

# **확장** — 출장 규정(식비 30,000원, 숙박비 100,000원)으로 2박 3일 출장의 최대 출장비를 계산한다.
# (식비는 3일, 숙박비는 2박)

# **도전** — 대화 10번에 매번 입력 800 토큰, 출력 300 토큰을 썼다. 입력 단가는 1,000 토큰당 0.15, 
# 출력 단가는 0.6일 때 총비용을 `round()`로 소수점 둘째 자리까지 반올림해 출력한다.

join_months = 8
leave_days = join_months*1
print(leave_days)

meals = 30000
hotel = 100000
cost = 3*meals + hotel*2
print(cost)

comment = 10
input_tokens = 800
output_tokens = 300
cost = 10 * (800/1000 * 0.15 + 300/1000 * 0.6)
print(round(cost,3))


# ///////////////////////////////////////////////////////////////////////////////(실습)

def test():
    print("데이터 추출")
    return True
print(1>1 and test())       #초기 조건이 False이기 때문에 and 뒤에 조건을 확인하지 않고 멈춤
print(1>1 or test())        #초기 조건이 False이지만 or 때문에 뒤에 조건을 확인

# ///////////////////////////////////////////////////////////////////////////////(비교논리 에러)