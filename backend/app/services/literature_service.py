from sqlalchemy.orm import Session

from app.models.user import User

from app.services.retrieval_service import RetrievalService
from app.services.llm_service import LLMService
from app.services.report_service import ReportService

from app.utils.prompt_loader import load_prompt


class LiteratureService:

    def __init__(self):
        self.retriever = RetrievalService()
        self.llm = LLMService()
        self.reports = ReportService()

    def generate(
        self,
        db: Session,
        user: User,
        paper_id: int
    ):

        chunks = self.retriever.search(
            db=db,
            paper_id=paper_id,
            query="Summarize the complete research paper including problem, methodology, dataset, results, strengths, limitations and future work.",
            top_k=15
        )

        if not chunks:
            return {
                "message": "No information found for this paper."
            }

        context = "\n\n".join(
            chunk["text"]
            for chunk in chunks
        )

        system_prompt = load_prompt("literature")

        user_prompt = f"""
Context:

{context}

Generate the literature review.
"""

        messages = [
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ]

        review = self.llm.generate(messages)

        report = self.reports.create(
            db=db,
            user_id=user.id,
            paper_id=paper_id,
            report_type="LITERATURE_REVIEW",
            title="Literature Review",
            content=review
        )

        return {
            "report_id": report.id,
            "paper_id": paper_id,
            "report_type": report.report_type,
            "title": report.title,
            "review": review
        }