from json import dumps, loads
from sqlalchemy.orm import Session
from app.models.chat import Chat
from app.models.chunk import Chunk
from app.services.llm_service import LLMService
from app.services.retrieval_service import RetrievalService
from app.utils.prompt_loader import load_prompt

class ChatService:
    def __init__(self):
        self.retriever = RetrievalService()
        self.llm = LLMService()
    def ask(self,db: Session,user_id: int,paper_id: int,question: str):
        chunks = self.retriever.search(db=db,paper_id=paper_id,query=question,top_k=5)
        context = "\n\n".join(
            chunk["text"]
            for chunk in chunks
        )
        system_prompt = load_prompt("chat")
        user_prompt = f"""
        Context: {context}
        Question: {question}
        Answer only from the supplied context.
        If the answer cannot be found,
        say that the paper doesn't contain enough information.
        Always answer clearly.
        """
        messages=[
            {
                "role": "system",
                "content": system_prompt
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
        return (db.query(Chat).filter(
                Chat.user_id == user_id,
                Chat.paper_id == paper_id
            )
            .order_by(Chat.created_at.asc())
            .all()
        )
    def get_chat(self,db: Session,user_id: int,chat_id: int):
        return (db.query(Chat).filter(
                Chat.id == chat_id,
                Chat.user_id == user_id
            )
            .first()
        )
    def delete_chat(self,db: Session,user_id: int,chat_id: int):
        chat = (db.query(Chat).filter(
                Chat.id == chat_id,
                Chat.user_id == user_id
            )
            .first()
        )
        if not chat:
            return False
        db.delete(chat)
        db.commit()
        return True
    def clear_paper_chat(self,db: Session,user_id: int,paper_id: int):
        chats = (db.query(Chat).filter(
                Chat.user_id == user_id,
                Chat.paper_id == paper_id
            )
            .all()
        )
        for chat in chats:
            db.delete(chat)
        db.commit()
        return True