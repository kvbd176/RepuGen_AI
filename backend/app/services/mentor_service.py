from sqlalchemy.orm import Session

from app.services.llm_service import LLMService
from app.services.report_service import ReportService
from app.services.retrieval_service import RetrievalService
from app.utils.prompt_loader import load_prompt


class MentorService:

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
            query="Explain this research paper and mentor me.",
            top_k=15
        )

        if not chunks:
            return {
                "report_id": None,
                "guidance": "No content could be retrieved from this paper."
            }

        context = "\n\n".join(
            chunk["text"]
            for chunk in chunks
        )

        system_prompt = load_prompt("mentor")

        user_prompt = f"""
Paper Context:

{context}

Generate a complete research mentor response.

Follow every section mentioned in the system prompt.

Do not invent information.

If something is missing from the paper, explicitly mention it instead of making assumptions.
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

        guidance = self.llm.generate(messages)

        report = self.reports.create(
            db=db,
            user_id=user_id,
            paper_id=paper_id,
            comparison_paper_id=None,
            report_type="MENTOR_GUIDANCE",
            title="AI Research Mentor",
            content=guidance
        )

        return {
            "report_id": report.id,
            "guidance": guidance
        }