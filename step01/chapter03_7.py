#모듈(파일)·패키지(folder)
#내 코드를 모듈과 패키지로 나누며, API 키 같은 비밀 값을 .env 파일로 안전하게 관리한다.챗봇 코드가 app/ 패키지 안의 여러 파일로 나뉜다.
#모듈(module)은 파이썬 코드가 담긴 .py 파일 하나다. 다른 파일에서 import로 가져다 쓸 수 있다.

import datetime
import random
import math


now = datetime.datetime.now()                         #datetime파일안에 있는 datetime 객체
print(type(now))
print(now.strftime("%Y-%m-%d %H:%M"))

greetings = ["안녕하세요!", "반갑습니다!", "무엇을 도와드릴까요?"]
print(random.choice(greetings))                         #random 파일안에 있는 choice 함수

print(math.ceil(7 / 2))                                 #올림처리 3.1,3.2든 


from datetime import datetime
from math import ceil as round_up

print(datetime.now().year)
print(round_up(3.2))



#///////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# step01/chapter08.py
import app.chat_utils as chat_utils

conversation = []
chat_utils.add_message(conversation, "system", "너는 사내 규정 도우미다.")
chat_utils.add_message(conversation, "user", "연차는 며칠이야?")
print(chat_utils.format_history(conversation, show_system=True))
print(chat_utils.ALLOWED_ROLES)

###모듈 명령어(-m): uv run python -m  step01.chapter03_7
#그 외 방식
# from app.chat_utils import add_message, format_history, ALLOWED_ROLES

# conversation = []
# add_message(conversation, "system", "너는 사내 규정 도우미다.")
# add_message(conversation, "user", "연차는 며칠이야?")
# print(format_history(conversation, show_system=True))
# print(ALLOWED_ROLES)

import os
from dotenv import load_dotenv

load_dotenv()          # .env 파일을 읽어 환경 변수로 등록

api_key = os.getenv("OPENAI_API_KEY")
model = os.getenv("MODEL_NAME", "gpt-6-luna")
timeout = os.getenv("TIMEOUT_SECONDS", "30")   #환경 변수는 항상 문자열이다. 숫자로 쓰려면 int(timeout)처럼 변환한다.

print("API 키 설정 여부:", bool(api_key))
print(f"모델: {model}")
print(f"타임아웃: {timeout} ({type(timeout).__name__})")
print(os.getenv("NOT_EXIST"))



#**기본** — `app/chat_utils.py`에 7장 실습의 `is_valid_message()`와 `trim_history()`를 추가하고, 
#`step01/chapter08.py`에서 import해 사용한다(실행은 `uv run python -m step01.chapter08`).

import app.chat_utils as chat_utils

conversation = {}
chat_utils.is_valid_message(conversation)
chat_utils.is_valid_message(conversation)
chat_utils.is_valid_message(conversation)
print(chat_utils.trim_history(conversation, max_messages=2))
print(chat_utils.ALLOWED_ROLES)


#**확장** — `make_message()`가 메시지에 `"time"` 키로 현재 시각(`"%H:%M"` 형식)을 함께 넣도록 고친다.



#**도전** — `app/config.py`를 만들어 `.env`에서 `MODEL_NAME`과 `MAX_TOKENS`(정수)를 읽어 두고, 
#`step01/chapter08.py`에서 `from app.config import MODEL_NAME, MAX_TOKENS`로 가져다 출력한다. `MAX_TOKENS`가 `.env`에 없으면 500을 쓴다.