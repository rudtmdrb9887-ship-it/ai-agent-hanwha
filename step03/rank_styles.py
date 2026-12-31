# 확장 — step03/rank_styles.py
import math

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings

from app.rag.loader import load_document
from app.rag.splitter import split_by_article

load_dotenv()
embeddings = OpenAIEmbeddings(model="text-embedding-3-small", check_embedding_ctx_length=False)


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))


chunks = split_by_article(load_document("data/docs/alab_rules.pdf"))
doc_vectors = embeddings.embed_documents([c.page_content for c in chunks])  # 조항은 한 번만 임베딩

questions = [
    "출장 완료 후, 출장 보고서를 제출해야한다. 보고서의 제출 기한을 알려 주십시오.",
    "출장 갔다 왔는데 보고서 언제까지 내?",
    "보고서 마감",
]
for q in questions:
    q_vec = embeddings.embed_query(q)
    scores = sorted(((cosine(q_vec, v), c.metadata["article"]) for v, c in zip(doc_vectors, chunks)), reverse=True)
    print(q)
    print("  " + ", ".join(f"{article}({score:.3f})" for score, article in scores[:5]))


    # # """1. 문체(어조)의 괴리 (격식체 vs 구어체)
	# • 사내 규정(alab_rules.pdf)은 "~하여야 한다", "~제출 기한" 같은 딱딱한 문어체/격식체로 작성되어 있습니다.
	# • 첫 번째 질문("제출 기한을 알려 주십시오")은 규정 문서와 문체가 비슷해 0.501이라는 높은 점수가 나왔습니다.
	# • 반면 두 번째 질문("언제까지 내?")은 일상적인 구어체이므로, 의미가 같더라도 벡터 공간에서 규정 문서와 거리가 멀어져 점수가 0.284로 반토막 났습니다.
	# 2. 핵심 문맥(키워드) 누락
	# • 세 번째 질문("보고서 마감")은 '출장'이라는 핵심 주제가 빠졌습니다.
	# • 규정집에는 출장 보고서 외에도 업무 보고, 결산 보고 등 여러 '보고서' 조항이 존재하므로, 다른 조항들(제58조, 제72조 등)과 점수가 비슷하게 분산되면서 정답(제43조)이 5위로 밀려났습니다.
    # 3. 단어의 길이와 정보량 차이
	# • 짧은 키워드("보고서 마감")는 문맥 정보가 부족해 긴 조항 텍스트와 비교할 때 벡터의 방향성이 모호해집니다."""