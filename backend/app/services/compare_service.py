from sqlalchemy.orm import Session

from app.models.user import User

from app.services.retrieval_service import RetrievalService
from app.services.llm_service import LLMService
from app.services.report_service import ReportService

from app.utils.prompt_loader import load_prompt


class CompareService:

    def __init__(self):
        self.retriever = RetrievalService()
        self.llm = LLMService()
        self.reports = ReportService()

    def compare(
        self,
        db: Session,
        user: User,
        paper1_id: int,
        paper2_id: int
    ):

        paper1_chunks = self.retriever.search(
            db=db,
            paper_id=paper1_id,
            query="Summarize the complete research paper including objective, methodology, dataset, models, results and future work.",
            top_k=15
        )

        paper2_chunks = self.retriever.search(
            db=db,
            paper_id=paper2_id,
            query="Summarize the complete research paper including objective, methodology, dataset, models, results and future work.",
            top_k=15
        )

        if not paper1_chunks or not paper2_chunks:
            return {
                "message": "Unable to retrieve one or both papers."
            }

        context1 = "\n\n".join(
            chunk["text"]
            for chunk in paper1_chunks
        )

        context2 = "\n\n".join(
            chunk["text"]
            for chunk in paper2_chunks
        )

        system_prompt = load_prompt("compare")

        user_prompt = f"""
Paper 1

{context1}


Paper 2

{context2}


Compare these two research papers.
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

        comparison = self.llm.generate(messages)

        report = self.reports.create(
            db=db,
            user_id=user.id,
            paper_id=paper1_id,
            comparison_paper_id=paper2_id,
            report_type="PAPER_COMPARISON",
            title="Paper Comparison",
            content=comparison
        )

        return {
            "report_id": report.id,
            "comparison": comparison,
            "paper1_citations": [
                {
                    "page": chunk["page"],
                    "chunk_id": chunk["chunk_id"]
                }
                for chunk in paper1_chunks
            ],
            "paper2_citations": [
                {
                    "page": chunk["page"],
                    "chunk_id": chunk["chunk_id"]
                }
                for chunk in paper2_chunks
            ]
        }