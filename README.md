# 사내 규정 도우미

사내 규정 문서를 검색해 **근거 조항과 함께** 답하고, 직원의 **연차 조회·신청까지 처리하는** LLM 챗봇입니다.
FastAPI · Streamlit · LangChain · LangGraph를 단계별로 익히며 만든 학습 프로젝트입니다.

![Python](https://img.shields.io/badge/Python-3.13+-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?logo=langchain&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C)

> 규정 문서(에이랩 주식회사 취업규칙)와 직원 정보는 모두 실습용으로 만든 **가상의 데이터**입니다.

## 주요 기능

- **근거 있는 답변**: 조항 단위로 검색하고, 답변에 근거 조항 번호(`제26조` 등)를 붙입니다.
- **하이브리드 검색**: 벡터 검색(Chroma) + 키워드 검색(Kiwi 형태소 분석 + BM25)을 RRF로 합칩니다. 질문 다시 쓰기와 리랭커를 선택할 수 있습니다.
- **업무 에이전트**: LangGraph 그래프가 규정 검색, 연차 조회, 날짜 계산, 웹 검색 중 필요한 도구를 골라 씁니다.
- **사람 승인(Human-in-the-loop)**: 연차 신청·취소는 직원이 승인해야 실행됩니다. 승인, 수정 후 승인, 거절을 고를 수 있습니다.
- **대화 기억**: 서버가 SQLite에 대화를 저장하고, 오래된 대화는 요약합니다.
- **MCP**: 규정 검색을 MCP 서버로 제공하고, 외부 MCP 도구(시간)를 붙여 씁니다.
- **평가 체계**: 검색 점수, 답변 품질, 에이전트 도구 선택을 평가셋으로 측정합니다.

## 동작 구조

```mermaid
flowchart LR
    UI[Streamlit UI] --> API[FastAPI]
    API -->|/chat| LLM[OpenAI Responses API]
    API -->|/ask| RAG[RAG 체인]
    API -->|/agent| G[LangGraph 에이전트]
    RAG --> R[(Chroma + BM25)]
    RAG --> LLM
    G --> LLM
    G --> T[도구: 규정 검색 · 연차 · 날짜 · 웹]
    T --> R
    T --> DB[(인사 DB)]
    G --> CP[(대화 저장소)]
```

에이전트 그래프의 흐름은 다음과 같습니다.

```mermaid
flowchart LR
    S([질문]) -->|긴 대화| SUM[요약] --> M[모델 판단]
    S --> M
    M -->|일반 도구| TOOLS[도구 실행] --> M
    M -->|연차 신청·취소| AP[직원 승인] --> M
    M -->|답하기| A([구조화된 답변])
```

## 기술 스택

| 구분 | 사용 기술 |
|---|---|
| 서버 · 화면 | FastAPI, Uvicorn, Streamlit |
| LLM | OpenAI (LangChain `ChatOpenAI`, Responses API, 구조화 출력) |
| 에이전트 | LangGraph, SQLite 체크포인터, MCP |
| 검색 | Chroma, `text-embedding-3-small`, Kiwi, BM25, Cross-Encoder / FlashRank |
| 문서 로더 | TXT · MD · PDF · DOCX · HWP (olefile로 직접 구현) |
| 개발 도구 | uv, pytest, LangSmith(선택) |

## 시작하기

### 준비물

- Python 3.13 이상
- [uv](https://docs.astral.sh/uv/)
- OpenAI API 키

### 설치

```bash
uv sync
cp .env.example .env    # Windows PowerShell: Copy-Item .env.example .env
```

`.env`에 `OPENAI_API_KEY`를 넣습니다.

> **주의:** 값을 비워 둔 줄(`MODEL_NAME=` 등)은 기본값이 아니라 빈 문자열로 읽혀 실행이 실패할 수 있습니다. 쓰지 않는 줄은 **지우세요.**

실습용 인사 DB를 만듭니다.

```bash
uv run python -m step05.make_hr_db          # 직원 3명과 올해 연차 기록
uv run python -m step06.add_requests_table  # 연차 신청 테이블
```

`make_hr_db`를 다시 실행하면 DB를 새로 만들기 때문에 `add_requests_table`도 다시 실행해야 합니다.

### 실행

터미널 두 개를 사용합니다. 모든 명령은 프로젝트 루트에서 실행합니다.

```bash
uv run uvicorn app.main:app --reload   # API 서버: http://127.0.0.1:8000/docs
uv run streamlit run ui.py             # 화면
```

벡터 DB는 처음 검색할 때 자동으로 만들어집니다(임베딩 API 호출).

화면의 사이드바에서 세 가지 모드를 고릅니다.

| 모드 | 설명 | 질문 예 |
|---|---|---|
| 업무 도우미 | 도구를 쓰는 에이전트 | "다음 주 금요일에 연차 하루 신청해 줘" |
| 규정 검색 | RAG 답변 + 검색된 조항 표시 | "연차는 며칠 전에 신청해야 해?" |
| 자유 대화 | 검색 없는 대화 | "안녕하세요" |

## API

| 메서드 | 경로 | 설명 |
|---|---|---|
| GET | `/health` | 상태 확인 |
| POST | `/chat` | 자유 대화 (`session_id`, `message`) |
| GET · DELETE | `/chat/{session_id}/history` · `/chat/{session_id}` | 대화 기록 조회 · 초기화 |
| POST | `/ask` | 규정 검색 답변 (`question`, `k`, `history`) |
| POST | `/agent` | 업무 도우미 (`question`, `employee_id`, `thread_id`). 승인이 필요하면 `pending` 반환 |
| POST | `/agent/resume` | 승인 대기 처리 (`type`: `approve` · `edit` · `reject`). 대기가 없으면 409 |
| CRUD | `/memos` | FastAPI 연습용 메모 API (메모리 저장) |

```bash
curl -X POST http://127.0.0.1:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "연차는 며칠 전에 신청해야 해?"}'
```

## 에이전트 도구

| 도구 | 하는 일 | 조건 |
|---|---|---|
| `search_rules` | 사내 규정 검색 | 항상 |
| `my_leave` | 본인 연차 현황 조회 (읽기 전용) | 항상 |
| `submit_leave_request` | 연차 신청 (3일 전 · 주말 · 남은 일수 검사) | 승인 필요 |
| `cancel_leave_request` | 본인의 연차 신청 취소 | 승인 필요 |
| `add_business_days` | 영업일 계산 (주말 · 창립기념일 제외) | 항상 |
| `today` / `get_current_time` | 오늘 날짜 | MCP를 켜면 `get_current_time` |
| `web_search` | 규정 밖의 공개 정보 (Tavily) | `TAVILY_API_KEY`가 있을 때 |

## MCP 서버

규정 검색을 다른 에이전트에서도 쓸 수 있습니다. 읽기 도구(`search_rules`, `get_article`)만 제공합니다.

```bash
uv run python -m app.mcp_server          # stdio
uv run python -m app.mcp_server --http   # http://127.0.0.1:8001/mcp
```

## 설정 (`.env`)

| 키 | 기본값 | 설명 |
|---|---|---|
| `OPENAI_API_KEY` | (필수) | OpenAI API 키 |
| `MODEL_NAME` | `gpt-6-luna` | 답변 모델 |
| `REASONING_EFFORT` · `JUDGE_EFFORT` | `none` · `medium` | 답변 · 채점 추론 강도 |
| `MAX_OUTPUT_TOKENS` | `800` | 최대 출력 토큰 |
| `HISTORY_TOKEN_BUDGET` | `3000` | `/chat`에 보낼 대화의 토큰 예산 |
| `RULES_PATH` | `data/docs/alab_rules.pdf` | 규정 문서 |
| `TOP_K` | `4` | 검색해 올 조항 수 |
| `SEARCH_MODE` | `vector` | `vector` · `keyword` · `hybrid` |
| `QUERY_REWRITE` | `none` | `none` · `rewrite` · `multi` |
| `RERANKER` | `none` | `none` · `flashrank` · `cross-encoder` |
| `RAG_CHECK` | `false` | 검색 결과를 채점하고 부족하면 다시 검색 |
| `AGENT_MAX_STEPS` | `6` | 에이전트의 도구 호출 단계 상한 |
| `MEMORY_KEEP_TURNS` | `3` | 요약하지 않고 남기는 최근 질문 수 |
| `MCP_ENABLED` | `false` | MCP 시간 서버 사용 |
| `TAVILY_API_KEY` | (없음) | 웹 검색 (선택) |

LangSmith 추적을 쓰려면 LangSmith 환경변수(`LANGSMITH_API_KEY`, `LANGSMITH_TRACING`)를 추가합니다.

## 테스트와 평가

```bash
uv run pytest --ignore=tests/test_eval.py   # 단위 테스트
uv run pytest                               # 실제 LLM 평가 포함 (비용 발생)

uv run python -m evals.retrieval --search hybrid --label 이름   # 검색 점수
uv run python -m evals.run_eval --rag --runs 3 --label 이름     # 답변 품질
uv run python -m evals.agent_eval --runs 3 --label 이름         # 에이전트
```

### 검색 방법 비교

35문항, k=4 기준 (2026-12-18, 전체 기록: [`evals/history.csv`](evals/history.csv))

| 구성 | Hit@4 | MRR | Recall@4 | 문항당 |
|---|---|---|---|---|
| vector | 88.6% | 0.819 | 86.7% | 0.34초 |
| hybrid | 97.1% | 0.902 | 93.8% | 0.30초 |
| hybrid + rewrite | 100% | 0.938 | 96.7% | 1.67초 |
| hybrid + cross-encoder | 100% | 0.952 | 96.7% | 3.88초 |

시험한 FlashRank 모델(`ms-marco-MultiBERT-L-12`)은 이 한국어 평가셋에서 Hit@4가 25%에 그쳤습니다(32문항 기준).

### 에이전트 평가

17문항 × 3회 평균

| 설정 | 도구 선택 | 승인 처리 | 규칙 | 모두 통과 | 평균 도구 수 | 문항당 |
|---|---|---|---|---|---|---|
| `RAG_CHECK=false` | 100% | 94% | 100% | 94% | 1.31 | 3.7초 |
| `RAG_CHECK=true` | 98% | 94% | 96% | 88% | 1.25 | 4.4초 |

승인 처리의 목표는 100%이며, 아직 달성하지 못했습니다.

## 프로젝트 구조

```
app/
├── main.py            # FastAPI 앱
├── routers/           # chat · ask · agent · memos
├── agent/             # 도구, 직접 만든 에이전트 루프, MCP 클라이언트, 실행 서비스
├── graph/             # LangGraph 에이전트, Self-RAG
├── rag/               # 문서 로더, 조항 분할, 검색, 질문 다시 쓰기, 리랭커
├── llm.py             # LLM 호출과 오류 처리
├── guards.py          # 인젝션 감지, 프롬프트 유출 차단, 답변 점검
└── mcp_server.py      # 규정 MCP 서버
prompts/               # 프롬프트 (마크다운)
evals/                 # 평가셋과 평가 스크립트
tests/                 # pytest
data/docs/             # 규정 문서 (txt · pdf · docx · hwp)
step01/ ~ step06/      # 단계별 실습 코드
ui.py                  # Streamlit 화면
```

## 학습 단계

| 폴더 | 주제 |
|---|---|
| `step01` | Python 기초, FastAPI, LLM 챗봇 만들기 |
| `step02` | LLM API, 프롬프트, 토큰·비용, 평가 |
| `step03` | LangChain, 문서 로딩·분할, 임베딩, RAG |
| `step04` | 검색 고도화: BM25, 하이브리드, 질문 다시 쓰기, 리랭커 |
| `step05` | 도구 호출, 에이전트, MCP |
| `step06` | LangGraph, 대화 기억, 사람 승인, 멀티 에이전트 |

## 알려진 한계

- **로그인이 없습니다.** `employee_id`를 요청으로 받기 때문에 누구나 다른 직원으로 조회·신청할 수 있습니다. 실제 서비스에 그대로 사용하면 안 됩니다.
- 화면의 승인 카드는 연차 신청에 맞춰져 있어, 신청 취소의 내용(신청 번호)은 제대로 표시되지 않습니다.
- 부서장 승인 흐름은 없습니다.
- 날짜 계산은 법정 공휴일을 반영하지 않습니다.
- 대화 저장소(`data/checkpoints.db`)를 정리하는 규칙이 없어 계속 커집니다.
- MCP 서버의 HTTP 모드에는 인증이 없습니다.
- 조항 분할은 `제N조 (제목)` 형식의 문서를 전제로 합니다.
