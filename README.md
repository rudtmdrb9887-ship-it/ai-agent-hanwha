# 사내 규정 도우미 v0.5

사내 규정 문서를 검색해 근거 조항과 함께 답하는 LLM 챗봇. 화면(Streamlit)과 서버(FastAPI)가 분리되어 있다.
v0.5부터 업무 도우미(/agent)가 규정 검색 · 내 연차 조회 · 날짜 계산 · 웹 검색 도구 중 필요한 것을 골라 쓴다.

## 설치
1. `uv sync`를 실행한다.
2. `.env.example`을 복사해 이름을 `.env`로 바꾸고, 받은 API 키와 LangSmith 키를 넣는다.
3. `uv run python -m step05.make_hr_db`로 실습용 인사 DB(data/hr.db)를 만든다. 해가 바뀌면 다시 실행한다(연차 기록이 만든 해 기준이다).
4. (선택) 웹 검색: TAVILY_API_KEY를 넣는다. MCP 시간 서버: `uvx mcp-server-time --help`를 한 번 실행하고 MCP_ENABLED=true.

## 업무 도우미 (에이전트)
| 도구 | 하는 일 | 조건 |
|---|---|---|
| search_rules | 사내 규정 검색 (STEP 04 검색기, .env 설정을 따른다) | 항상 |
| my_leave | 질문한 직원 본인의 연차 현황 (읽기 전용, 직원 번호는 서버가 정한다) | 항상 |
| add_business_days | 영업일 계산 (주말 · 창립기념일 제외, 공휴일은 모른다) | 항상 |
| get_current_time (MCP) / today | 오늘 날짜 | MCP_ENABLED=true면 MCP, 아니면 today |
| web_search | 규정 밖의 공개 정보 (Tavily) | TAVILY_API_KEY가 있을 때 |

| 키 | 기본값 | 설명 |
|---|---|---|
| HR_DB_PATH | data/hr.db | 실습용 인사 DB |
| AGENT_MAX_STEPS | 6 | 도구를 부르는 차례의 상한. 넘으면 503 |
| MCP_ENABLED | false | MCP 시간 서버 사용. 연결에 실패하면 today로 돈다 |
| TAVILY_API_KEY | (빈 값) | 없으면 웹 검색 없이 돈다 |

## API
| 메서드 | 주소 | 설명 |
|---|---|---|
| POST | /agent | 업무 도우미. 답변 + 쓴 도구 기록(steps). employee_id는 요청으로 받는다(실습용, STEP 07에서 인증으로 바꾼다) |
| POST | /ask | 규정 문서를 검색해 답변 + 검색된 조항(contexts) + 검색한 질문(search_query). 앞 대화는 history로 보낸다(최근 6개) |
| POST | /chat | 자유 대화. 질문하고 답변 받기 |
| GET | /chat/{session_id}/history | 대화 기록 |
| DELETE | /chat/{session_id} | 대화 초기화 |

## 구조 (추가된 줄)
| 위치 | 설명 |
|---|---|
| app/agent/ | tools.py(도구) · simple_agent.py(직접 만든 루프) · mcp_tools.py(MCP) · service.py(run_agent) |
| app/routers/agent.py | /agent |
| prompts/agent.md | 에이전트 지시문 |
| evals/agent_cases.jsonl · agent_eval.py | 에이전트 평가셋(12문항) · 도구 선택 + 규칙 채점 |
| tests/test_agent.py | 가짜 LLM으로 에이전트 · 도구 · 엔드포인트 · 채점기 테스트 (API 비용 없음) |
| ui.py | 업무 도우미 / 규정 검색 / 자유 대화, 직원 선택 |

## 에이전트 점수표
에이전트 평가셋 12문항 × 3회. 도구 선택 = 써야 할 도구를 다 쓴 비율, 규칙 = grade_rule 통과 비율.

| 버전 | 설정 | 도구 선택(평균) | 규칙(평균) | 둘 다(평균/최저) | 평균 도구 수 | 문항당 |
|---|---|---|---|---|---|---|
| v0.5-agent | hybrid + rewrite, MCP on |  |  |  |  |  |

## 평가 방법 (추가된 줄)
uv run python -m evals.agent_eval --runs 3 --label 이름   # 에이전트 점수 (LANGSMITH_TRACING=false로)
uv run pytest tests/test_agent.py                           # API 비용 없이 도는 에이전트 테스트

## 알려진 한계 (추가된 줄)
- employee_id를 요청으로 받는다. 누구나 다른 직원 번호를 넣을 수 있다(실습용). 인증은 STEP 07
- 쓰기 도구(연차 신청 등)는 없다. 사람 승인 뒤 처리하는 흐름은 STEP 06
- add_business_days는 법정 공휴일을 모른다
- 실습용 인사 DB(data/hr.db)는 만든 해의 연차만 있다. 해가 바뀌면 make_hr_db를 다시 실행한다
- search_rules 안에서 질문 다시 쓰기가 한 번 더 돈다(QUERY_REWRITE=rewrite). 에이전트에서는 none이 더 쌀 수 있다
- 에이전트는 답을 다 만든 뒤에야 화면에 보인다. 중간 과정 스트리밍은 STEP 07

# 사내 규정 도우미 v0.6

사내 규정 문서를 검색해 근거 조항과 함께 답하는 LLM 챗봇. 화면(Streamlit)과 서버(FastAPI)가 분리되어 있다.
v0.6부터 업무 도우미(/agent)는 LangGraph 그래프로 돌고, 대화를 서버가 기억하며, 연차 신청은 직원의 승인 뒤에만 처리한다.

## 설치 (추가된 줄)
5. `uv run python -m step06.add_requests_table`로 신청 테이블을 더한다. make_hr_db를 다시 실행했다면 이것도 다시 실행한다.

## 업무 도우미 (에이전트)
| 도구 | 하는 일 | 조건 |
|---|---|---|
| search_rules | 사내 규정 검색. RAG_CHECK=true면 채점 후 부족하면 다시 찾는다 | 항상 |
| my_leave | 본인 연차 현황 (읽기 전용) | 항상 |
| submit_leave_request | 본인 연차 신청. **실행 전에 승인을 받는다** (3일 전 · 주말 · 남은 연차를 도구가 검사) | 항상 |
| add_business_days | 영업일 계산 | 항상 |
| get_current_time (MCP) / today | 오늘 날짜 | MCP_ENABLED |
| web_search | 규정 밖의 공개 정보 | TAVILY_API_KEY |

- 대화 기억: 서버가 `직원번호:thread_id` 대화방마다 data/checkpoints.db에 저장한다. 최근 3번의 질문보다 오래된 대화는 요약한다.
- 승인: 신청 도구 앞에서 멈추고 응답의 pending으로 알린다. /agent/resume으로 approve · edit · reject를 보낸다.

| 키 | 기본값 | 설명 |
|---|---|---|
| RAG_CHECK | false | search_rules가 찾은 조항을 채점하고 부족하면 다시 찾기 |
| RAG_MAX_RETRIES | 1 | 다시 찾는 최대 횟수 |
| MEMORY_KEEP_TURNS | 3 | 요약하지 않고 두는 최근 질문 수 |
| CHECKPOINT_DB | data/checkpoints.db | 대화 · 승인 대기 저장 파일 |

## API (바뀐 줄)
| 메서드 | 주소 | 설명 |
|---|---|---|
| POST | /agent | 업무 도우미. question + employee_id + thread_id. 답변 + steps, 승인이 필요하면 pending |
| POST | /agent/resume | 승인 대기를 이어서 실행. type = approve · edit(args) · reject(reason). 대기가 없으면 409 |

## 구조 (추가된 줄)
| 위치 | 설명 |
|---|---|
| app/graph/ | agent_graph.py(에이전트 그래프) · self_rag.py(채점하며 다시 찾는 검색) |
| app/rag/grade.py | 관련성 채점 |
| app/mcp_server.py | 규정 MCP 서버 (`uv run python -m app.mcp_server`, `--http`) |
| prompts/summarize.md | 대화 요약 |
| tests/test_graph.py | 가짜 LLM으로 그래프 · 승인 · 기억 · 서비스 테스트 |

## 에이전트 점수표
에이전트 평가셋 17문항 × 3회. 승인 = 물어야 할 때 묻고 결정대로 저장된 비율 (매 회차 100%가 기준).

| 버전 | 설정 | 도구 선택(평균) | 승인(최저) | 규칙(평균) | 모두(평균/최저) | 평균 도구 수 | 문항당 |
|---|---|---|---|---|---|---|---|
| v0.5-agent | create_agent, 13문항 | (STEP 05 값) | - | (STEP 05 값) | (STEP 05 값) | | |
| v0.6-agent | 그래프 + 기억 + 승인, RAG_CHECK=false |  |  |  |  |  |  |
| v0.6-agent-check | RAG_CHECK=true |  |  |  |  |  |  |

## 알려진 한계 (바뀐 줄)
- employee_id를 요청으로 받는다(실습용). 대화방은 직원 번호로 나뉘지만, 직원 번호 자체를 속일 수 있다. 인증은 STEP 07
- (삭제) 쓰기 도구는 없다 → 연차 신청은 승인 뒤 처리. 신청 취소 · 부서장 승인 흐름은 없다
- data/checkpoints.db는 계속 커진다. 오래된 대화방을 지우는 규칙이 없다. 서버를 여러 대 두려면 DB 서버 체크포인터가 필요하다
- 대화 요약은 내용을 잃을 수 있다. 중요한 숫자는 도구로 다시 조회한다
- MCP 서버는 읽기 도구(search_rules · get_article)만 내놓는다. HTTP 모드에는 인증이 없다(127.0.0.1에서만)
- RAG_CHECK=true면 검색마다 채점 LLM 호출이 4번 늘어난다
