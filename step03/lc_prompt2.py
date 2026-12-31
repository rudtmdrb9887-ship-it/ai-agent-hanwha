# 기본 — step03/lc_prompt2.py
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()

prompt = ChatPromptTemplate.from_messages([
    ("system", "너는 {company}의 사내 규정 도우미다. {style}으로 답한다. 질문한 사람은 {years}년 차 직원이다."),
    ("user", "{question}"),
])

print(prompt.input_variables)

filled = prompt.invoke({
    "company": "에이랩 주식회사",
    "style": "존댓말 한 문장",
    "years": 1,
    "question": "연차는 며칠이야?",
})
for m in filled.to_messages():
    print(f"[{m.type}] {m.content}")

llm = ChatOpenAI(model="gpt-6-luna", use_responses_api=True, reasoning={"effort": "none"})
print("\n답변:", llm.invoke(filled).text)