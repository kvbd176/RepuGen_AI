import uuid

from app.models.chunk import Chunk


TARGET_WORDS = 250
OVERLAP_WORDS = 40


def create_chunks(db, paper, pages):

    saved_chunks = []

    all_text = ""

    for page in pages:

        all_text += f"\n\n[PAGE {page['page']}]\n"
        all_text += page["text"]

    words = all_text.split()

    start = 0

    while start < len(words):

        end = min(
            start + TARGET_WORDS,
            len(words)
        )

        chunk_words = words[start:end]

        chunk_text = " ".join(chunk_words)

        page = 1

        for p in pages:

            if f"[PAGE {p['page']}]" in chunk_text:
                page = p["page"]

        chunk = Chunk(
            paper_id=paper.id,
            page=page,
            text=chunk_text,
            word_count=len(chunk_words)
        )

        db.add(chunk)
        db.flush()

        saved_chunks.append(chunk)

        start += TARGET_WORDS - OVERLAP_WORDS

    db.commit()

    return saved_chunks