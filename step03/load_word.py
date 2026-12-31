# step03/load_docx.py — Word(.docx) 파일에서 글자 꺼내 Document로 만들기
from pathlib import Path

from docx import Document as DocxDocument
from langchain_core.documents import Document

path = Path("data/docs/alab_rules.docx")
word = DocxDocument(path)

# 1) 본문 문단: 빈 줄은 건너뛴다
lines = [p.text for p in word.paragraphs if p.text.strip()]

# 2) 표: 셀 내용을 " | "로 이어 한 줄로 만든다
for table in word.tables:
    for row in table.rows:
        lines.append(" | ".join(cell.text.strip() for cell in row.cells))

doc = Document(
    page_content="\n".join(lines),
    metadata={"source": path.as_posix(), "paragraphs": len(word.paragraphs), "tables": len(word.tables)},
)

print("메타데이터:", doc.metadata)
print("글자 수:", len(doc.page_content))
print("앞부분:\n", doc.page_content[:200])
