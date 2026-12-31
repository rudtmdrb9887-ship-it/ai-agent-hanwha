# step05/tool_call_basic.py — 1장: 도구 호출 한 번 따라가기 (LLM 호출 비용이 든다)
import asyncio

from langchain_core.messages import HumanMessage, ToolMessage

from app.agent.tools import add_business_days, today
from app.config import AGENT_MAX_STEPS
from app.llm import chat_model

tools = [add_business_days, today]
tools_by_name = {t.name: t for t in tools}  # 모델이 말한 도구 이름 → 실제 도구

llm_with_tools = chat_model.bind_tools(tools)  # ① 도구 설명서를 모델에 붙인다

async def main() -> None:
    question = "오늘부터 3영업일 뒤는?"
    messages = [HumanMessage(question)]

    # '오늘부터 3영업일 뒤'처럼 도구가 차례로 여러 번 필요할 수 있어서,
    # 모델이 도구를 더 부르지 않을 때까지 반복한다 (무한 반복 방지로 횟수 제한)
    for step in range(1, AGENT_MAX_STEPS + 1):
        ai = await llm_with_tools.ainvoke(messages)  # ② 모델은 답 대신 '이 도구를 이렇게 불러 달라'고 한다
        print(f"[{step}] text:", repr(ai.text), "/ tool_calls:", ai.tool_calls)
        messages.append(ai)
        if not ai.tool_calls:  # 도구 요청이 없으면 이것이 최종 답이다 (⑤)
            print("최종 답   :", ai.text)
            return
        for call in ai.tool_calls:
            result = tools_by_name[call["name"]].invoke(call["args"])  # ③ 실행은 우리 코드가 한다
            print("도구 결과 :", result)
            messages.append(ToolMessage(result, tool_call_id=call["id"]))  # ④ 결과를 돌려준다
    print(f"{AGENT_MAX_STEPS}번 안에 끝나지 않았다")


asyncio.run(main())