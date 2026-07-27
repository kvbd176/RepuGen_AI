from sqlalchemy.orm import Session

from app.services.llm_service import LLMService
from app.services.report_service import ReportService
from app.services.retrieval_service import RetrievalService
from app.utils.prompt_loader import load_prompt


class RoadmapService:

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
            query="Generate a research roadmap for this paper.",
            top_k=15
        )

        if not chunks:
            return {
                "report_id": None,
                "roadmap": "No paper content available."
            }

        context = "\n\n".join(
            chunk["text"]
            for chunk in chunks
        )

        system_prompt = load_prompt("roadmap")

        user_prompt = f"""
Paper Context:

{context}

Generate a detailed learning and research roadmap.

Follow every section in the system prompt.

If some information is missing, mention it instead of making assumptions.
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

        roadmap = self.llm.generate(messages)

        report = self.reports.create(
            db=db,
            user_id=user_id,
            paper_id=paper_id,
            comparison_paper_id=None,
            report_type="RESEARCH_ROADMAP",
            title="Research Roadmap",
            content=roadmap
        )

        return {
            "report_id": report.id,
            "roadmap": roadmap
        }