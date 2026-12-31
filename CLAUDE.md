# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 프로젝트 개요

"에이랩 주식회사 사내 규정 도우미" — 단계별로 배우며 만드는 FastAPI + LangChain(OpenAI) 챗봇/RAG 학습 프로젝트. 문서와 주석, 프롬프트는 한국어다. `step01`~`step03`은 장(chapter)별 실습 스크립트이고, 실제 앱 코드는 `app/`에 있다.

## 명령어

패키지 관리는 **uv**다(`.venv`에 pip가 없다). 의존성 추가는 `uv add <패키지>` 또는 `uv pip install <패키지>`를 쓴다. 시스템 `pip`는 `.venv`가 아니라 다른 Python에 설치되므로 쓰지 않는다. Python은 3.13 이상이다.

```
uv run uvicorn app.main:app --reload      # API 서버 (GET /health, /chat, /memos)
uv run streamlit run ui.py                # Streamlit UI
uv run pytest tests/test_garders.py       # 단위 테스트 (LLM 호출 없음)
uv run pytest                            # 전체 — test_eval.py는 실제 LLM을 호출해 비용이 든다
uv run python -m evals.run_eval --runs 3 --label 이름   # 평가 실행 (결과: evals/results/)
uv run python step03/split_long.py        # 실습 스크립트는 반드시 프로젝트 루트에서 실행
```

- 실습 스크립트(`step0N/*.py`)는 `app.*` import와 `data/docs/...` 상대 경로를 쓰므로 루트(`D:\ai_agent`)에서 실행해야 한다.
- 환경변수는 `.env`(`.env.example` 참고): `OPENAI_API_KEY`, `MODEL_NAME`, `REASONING_EFFORT`, `JUDGE_EFFORT`, `MAX_OUTPUT_TOKENS`, `HISTORY_TOKEN_BUDGET`. 평가 통과 기준은 `MIN_PASS_RATE`(기본 0.8).
- pytest는 `pythonpath=["."]`, `testpaths=["tests"]`로 설정돼 있다.

## 아키텍처

**요청 흐름 (`app/routers/chat.py`)**: `POST /chat` → 인젝션 의심 입력 로깅(`guards.looks_like_injection`, 차단하지 않고 경고만) → `Conversation`(세션별 대화, `storage`로 `data/conversations/`에 저장) 로드, 비어 있으면 system 프롬프트 추가 → `history.trim_by_tokens`로 `HISTORY_TOKEN_BUDGET` 안으로 자름 → `llm.generate_answer` → 시스템 프롬프트 유출 시 `BLOCKED_ANSWER`로 대체(`guards.leaks_prompt`) → `check_answer` 경고 → 대화 저장. `memos` 라우터는 별도의 단순 CRUD 예제다.

**LLM 계층 (`app/llm.py`)**: LangChain `ChatOpenAI`를 **Responses API**(`use_responses_api=True`)로 쓰고, `with_structured_output(ChatAnswer, include_raw=True)`로 `app/schemas.py`의 `ChatAnswer`(answer, category, found_in_rules, sources) 구조로 받는다. 모든 실패는 `LLMError`로 바꿔 던지고 라우터가 503으로 변환한다. 토큰 사용량은 `raw.usage_metadata`에서 꺼낸다.

**프롬프트 (`prompts/*.md`, `app/prompts.py`)**: 시스템 프롬프트 등은 마크다운 파일이고 `load_prompt(name, **vars)`로 불러온다. `app/config.py`가 import 시점에 `SYSTEM_PROMPT`를 만든다. 프롬프트 변경은 평가(`evals/`)로 효과를 확인하는 흐름이다(`prompts/REDAME.md`에 버전별 점수표).

**평가 (`evals/`)**: `dataset.jsonl`의 질문을 실제 LLM에 보내고 `graders.py`의 규칙 채점(`grade_rule`)과 LLM 심판(`grade_judge`, `prompts/judge.md`)으로 채점한다. `tests/test_eval.py`가 이를 pytest로 감싼 것이다.

**RAG 문서 처리 (`app/rag/`)** — 현재 구축 중인 부분:
- `loader.py`: `load_document(path)`가 확장자(txt·md·pdf·docx·hwp)별로 `list[Document]`를 돌려준다. 새 형식은 `load_xxx()`를 만들고 `load_document()`에 분기를 추가한다. `.hwp`는 `hwp_loader.py`(olefile 기반).
- `splitter.py`: `split_by_article()`이 정규식(`제N조 (제목)`, `제N장`)으로 **조항 하나 = 청크 하나**로 자르고 메타데이터(article/title/chapter/source)를 붙인다. 쪽 번호 줄(`2 / 5`)은 제거한다. 긴 조항은 `RecursiveCharacterTextSplitter`로 한 번 더 자른다(`step03/split_long.py`). 이 정규식은 규정 문서 형식에 의존한다.
- 원본 문서는 `data/docs/`(`alab_rules.txt/.pdf/.hwp`).

## 주의사항

- `app/*.py`와 `ui.py` 곳곳에 장별 이전 버전이 **주석 처리된 채** 남아 있다(예: `app/llm.py`, `app/config.py`, `app/main.py` 상단). 실제 동작하는 코드는 주석이 아닌 맨 아래 버전이다. 수정할 때는 활성 코드만 고친다.
- 일부 파일(`tests/test_eval.py`, `ui.py`, `app/conversation.py`의 주석 등)은 한글이 깨진 인코딩으로 보일 수 있다. 터미널 출력 문제일 수 있으니 파일을 통째로 다시 쓰기 전에 인코딩을 확인한다.
- `README.md`는 비어 있다.
