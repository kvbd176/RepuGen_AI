import os
import fitz
from sqlalchemy.orm import Session
import numpy as np

from app.models.paper import Paper
from app.services.pdf_service import extract_pdf_text
from app.services.chunk_service import create_chunks
from app.models.chunk import Chunk
from app.services.embedding_service import generate_embeddings
from app.vector_db.faiss_store import FAISSStore
from app.models.chat import Chat
from app.models.report import Report


UPLOAD_DIR = "app/uploads"


def upload_paper(db: Session, file, user):
    if not file.filename.endswith(".pdf"):
        return None

    user_folder = os.path.join(UPLOAD_DIR, f"user_{user.id}")
    os.makedirs(user_folder, exist_ok=True)

    filepath = os.path.join(user_folder, file.filename)

    with open(filepath, "wb") as buffer:
        buffer.write(file.file.read())

    pdf = fitz.open(filepath)

    paper = Paper(
        user_id=user.id,
        title=file.filename.replace(".pdf", ""),
        filename=file.filename,
        filepath=filepath,
        file_size=os.path.getsize(filepath),
        total_pages=len(pdf)
    )

    db.add(paper)
    db.commit()
    db.refresh(paper)

    pages = extract_pdf_text(filepath)

    saved_chunks = create_chunks(
        db=db,
        paper=paper,
        pages=pages
    )

    chunks = (
        db.query(Chunk)
        .filter(
            Chunk.paper_id == paper.id,
            Chunk.embedding_created == False
        )
        .all()
    )

    if chunks:

        texts = [
            chunk.text
            for chunk in chunks
        ]

        vectors = generate_embeddings(texts)

        store = FAISSStore()

        for chunk, vector in zip(chunks, vectors):

            store.add_embedding(
                embedding=vector,
                chunk_id=chunk.id,
                paper_id=chunk.paper_id,
                page=chunk.page
            )

            chunk.embedding_created = True
            chunk.embedding_model = "all-MiniLM-L6-v2"

        store.save()
        db.commit()

    pdf.close()

    return paper

class PaperService:

    def get_all(
        self,
        db: Session,
        user_id: int
    ):

        return (
            db.query(Paper)
            .filter(
                Paper.user_id == user_id
            )
            .order_by(Paper.created_at.desc())
            .all()
        )

    def get_by_id(
        self,
        db: Session,
        user_id: int,
        paper_id: int
    ):

        return (
            db.query(Paper)
            .filter(
                Paper.id == paper_id,
                Paper.user_id == user_id
            )
            .first()
        )

    def delete(
        self,
        db: Session,
        user_id: int,
        paper_id: int
    ):

        paper = (
            db.query(Paper)
            .filter(
                Paper.id == paper_id,
                Paper.user_id == user_id
            )
            .first()
        )

        if not paper:
            return False

        if os.path.exists(paper.filepath):
            os.remove(paper.filepath)
            
        remaining_chunks = (db.query(Chunk).filter(Chunk.paper_id != paper_id).all())
        db.query(Chat).filter(
            Chat.paper_id == paper_id
        ).delete()

        db.query(Report).filter(
            Report.paper_id == paper_id
        ).delete()

        db.query(Chunk).filter(
            Chunk.paper_id == paper_id
        ).delete()

        db.delete(paper)

        db.commit()
        store = FAISSStore()
        if remaining_chunks:
            vectors = generate_embeddings(
                [
                    chunk.text
                    for chunk in remaining_chunks
                ]
            )
            rebuilt = []
            for chunk, vector in zip(remaining_chunks, vectors):
                rebuilt.append(
                    {
                        "embedding": np.array(
                            [vector],
                            dtype="float32"
                        ),
                        "chunk_id": chunk.id,
                        "paper_id": chunk.paper_id,
                        "page": chunk.page
                    }
                )
            store.rebuild(rebuilt)
        else:
            store.rebuild([])
        return True