from sqlalchemy.orm import Session

from app.services.llm_service import LLMService
from app.services.report_service import ReportService
from app.services.retrieval_service import RetrievalService
from app.utils.prompt_loader import load_prompt


class CitationService:

    def __init__(self):
        self.retriever = RetrievalService()
        self.llm = LLMService()
        self.reports = ReportService()

    def generate(
        self,
        db: Session,
        user_id: int,
        paper_id: int
    ):

        chunks = self.retriever.search(
            db=db,
            paper_id=paper_id,
            query="Evaluate research paper quality and trustworthiness.",
            top_k=15
        )

        if not chunks:
            return {
                "report_id": None,
                "trust_score": "No paper content available."
            }

        context = "\n\n".join(
            chunk["text"]
            for chunk in chunks
        )

        system_prompt = load_prompt("citation")

        user_prompt = f"""
Paper Context:

{context}

Evaluate the research paper.

Use every heading from the system prompt.

Do not hallucinate.

If something is missing,
state that clearly.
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

        analysis = self.llm.generate(messages)

        report = self.reports.create(
            db=db,
            user_id=user_id,
            paper_id=paper_id,
            comparison_paper_id=None,
            report_type="CITATION_TRUST_SCORE",
            title="Citation Trust Score",
            content=analysis
        )

        return {
            "report_id": report.id,
            "trust_score": analysis
        }