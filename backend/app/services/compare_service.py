from sqlalchemy.orm import Session
from app.models.user import User
from app.services.retrieval_service import RetrievalService
from app.services.llm_service import LLMService
from app.services.report_service import ReportService
from app.services.generated_output_service import GeneratedOutputService
from app.ai.prompt_registry import PROMPTS
from app.ai.context_builder import ContextBuilder

class CompareService:
    def __init__(self):
        self.retriever = RetrievalService()
        self.llm = LLMService()
        self.reports = ReportService()
        self.outputs = GeneratedOutputService()

    def compare(self,db: Session,user: User,paper1_id: int,paper2_id: int):
        first_paper = min(paper1_id,paper2_id)
        second_paper = max(paper1_id,paper2_id)
        module_name = (
            f"paper_comparison_"
            f"{first_paper}_"
            f"{second_paper}"
        )
        existing = self.outputs.get_latest_output(
            db=db,
            paper_id=first_paper,
            module=module_name
        )
        if existing:
            return {
                "output_id": existing.id,
                "comparison": existing.content,
                "version": existing.version,
                "cached": True,
                "paper1_citations": [],
                "paper2_citations": []
            }
        paper1_chunks = self.retriever.search(
            db=db,
            paper_id=paper1_id,
            query=(
                "Summarize objective, methodology, "
                "dataset, models, results and future work."
            ),
            top_k=15
        )
        paper2_chunks = self.retriever.search(
            db=db,
            paper_id=paper2_id,
            query=(
                "Summarize objective, methodology, "
                "dataset, models, results and future work."
            ),
            top_k=15
        )
        if not paper1_chunks or not paper2_chunks:
            return {
                "message":
                "Unable to retrieve one or both papers."
            }
        context1 = ContextBuilder.build(paper1_chunks)
        context2 = ContextBuilder.build(paper2_chunks)
        messages = [
            {
                "role": "system",
                "content": PROMPTS["compare"]
            },
            {
                "role": "user",
                "content": f"""
Paper 1 Context:{context1}
Paper 2 Context:{context2}
Compare these research papers.
"""
            }
        ]
        comparison = self.llm.generate(messages)
        saved_output = self.outputs.create_output(
            db=db,
            paper_id=first_paper,
            module=module_name,
            title="Paper Comparison",
            content=comparison
        )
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
            "output_id": saved_output.id,
            "report_id": report.id,
            "comparison": comparison,
            "version": saved_output.version,
            "cached": False,
            "paper1_citations": [
                {
                    "page": c.get("page"),
                    "chunk_id": c.get("chunk_id")
                }
                for c in paper1_chunks
            ],
            "paper2_citations": [
                {
                    "page": c.get("page"),
                    "chunk_id": c.get("chunk_id")
                }
                for c in paper2_chunks
            ]
        }