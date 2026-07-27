from sqlalchemy.orm import Session

from app.services.llm_service import LLMService
from app.services.report_service import ReportService
from app.services.retrieval_service import RetrievalService
from app.utils.prompt_loader import load_prompt


class DebateService:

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
            query="Debate this research paper.",
            top_k=15
        )

        if not chunks:
            return {
                "report_id": None,
                "debate": "No paper content available."
            }

        context = "\n\n".join(
            chunk["text"]
            for chunk in chunks
        )

        system_prompt = load_prompt("debate")

        user_prompt = f"""
Paper Context:

{context}

Generate a complete research debate.

Follow every heading from the system prompt.

If information is unavailable,
state that clearly.

Do not hallucinate.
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

        debate = self.llm.generate(messages)

        report = self.reports.create(
            db=db,
            user_id=user_id,
            paper_id=paper_id,
            comparison_paper_id=None,
            report_type="RESEARCH_DEBATE",
            title="Research Debate",
            content=debate
        )

        return {
            "report_id": report.id,
            "debate": debate
        }