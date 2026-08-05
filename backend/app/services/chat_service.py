from sqlalchemy.orm import Session
from app.models.chat import Chat
from app.services.llm_service import LLMService
from app.services.retrieval_service import RetrievalService
from app.ai.prompt_registry import PROMPTS
from app.ai.context_builder import ContextBuilder

class ChatService:
    def __init__(self):
        self.retriever = RetrievalService()
        self.llm = LLMService()

    def ask(self,db: Session,user_id: int,paper_id: int,question: str):
        chunks = self.retriever.search(
            db=db,
            paper_id=paper_id,
            query=question,
            top_k=5
        )
        if not chunks:
            context = ("No relevant paper information was found.")
        else:
            context = ContextBuilder.build_with_pages(chunks)
        user_prompt = f"""
        Research Paper Context:{context}
        Question:{question}
        Answer only using the supplied context.
        If the answer is unavailable,
        clearly mention that the paper does not contain enough information.
        """
        messages = [
            {
                "role": "system",
                "content": PROMPTS["chat"]
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ]
        answer = self.llm.generate(messages)
        citations = [
            {
                "page": chunk["page"],
                "chunk_id": chunk["chunk_id"],
                "score": chunk["score"],
                "confidence": chunk["confidence"]
            }
            for chunk in chunks
        ]
        chat = Chat(
            user_id=user_id,
            paper_id=paper_id,
            question=question,
            answer=answer,
            citations=citations
        )
        db.add(chat)
        db.commit()
        return {
            "answer": answer,
            "citations": citations
        }

    def history(self,db: Session,user_id: int,paper_id: int):
        return (
            db.query(Chat)
            .filter(
                Chat.user_id == user_id,
                Chat.paper_id == paper_id
            )
            .order_by(Chat.created_at.asc())
            .all()
        )

    def get_chat(self,db: Session,user_id: int,chat_id: int):
        return (
            db.query(Chat).filter(
                Chat.id == chat_id,
                Chat.user_id == user_id
            ).first()
        )

    def delete_chat(self,db: Session,user_id: int,chat_id: int):
        chat = self.get_chat(db,user_id,chat_id)
        if not chat:
            return False
        db.delete(chat)
        db.commit()
        return True

    def clear_paper_chat(self,db: Session,user_id: int,paper_id: int):
        (
            db.query(Chat).filter(
                Chat.user_id == user_id,
                Chat.paper_id == paper_id
            ).delete()
        )
        db.commit()
        return True