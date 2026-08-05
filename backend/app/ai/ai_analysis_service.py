from sqlalchemy.orm import Session

from app.models.user import User

from app.services.retrieval_service import RetrievalService
from app.services.llm_service import LLMService
from app.services.report_service import ReportService
from app.services.generated_output_service import GeneratedOutputService

from app.ai.prompt_registry import PROMPTS
from app.ai.context_builder import ContextBuilder
from app.ai.response_formatter import ResponseFormatter


MODULE_PROMPT_MAP = {
    "paper_summary": "summary",
    "literature_review": "literature",
    "research_gap": "gap",
    "mentor_guidance": "mentor",
    "research_roadmap": "roadmap",
    "research_debate": "debate",
    "citation_trust_score": "citation",
    "research_evolution": "evolution",
    "compare": "compare",
    "chat": "chat"
}

class AIAnalysisService:
    def __init__(self):
        self.retriever = RetrievalService()
        self.llm = LLMService()
        self.reports = ReportService()
        self.outputs = GeneratedOutputService()

    def generate(
        self,
        db: Session,
        user: User,
        paper_id: int,
        module: str,
        title: str,
        report_type: str,
        retrieval_query: str,
        top_k: int = 15,
        include_pages: bool = False,
        custom_instruction: str | None = None
    ):
        existing = self.outputs.get_latest_output(
            db=db,
            paper_id=paper_id,
            module=module
        )
        if existing:
            return ResponseFormatter.success(
                output_id=existing.id,
                report_id=None,
                paper_id=paper_id,
                title=existing.title,
                content=existing.content,
                version=existing.version,
                cached=True
            )
        chunks = self.retriever.search(
            db=db,
            paper_id=paper_id,
            query=retrieval_query,
            top_k=top_k
        )
        if not chunks:
            return ResponseFormatter.empty(
                "No information found for this paper."
            )
        if include_pages:
            context = ContextBuilder.build_with_pages(chunks)
        else:
            context = ContextBuilder.build(chunks)
        prompt_key = MODULE_PROMPT_MAP.get(module,module)
        system_prompt = PROMPTS.get(prompt_key)

        if not system_prompt:
            raise ValueError(f"Prompt not found for module: {module}")
        user_prompt = context
        if custom_instruction:
            user_prompt += f"""
Additional instructions:
{custom_instruction}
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
        answer = self.llm.generate(messages)
        output = self.outputs.create_output(
            db=db,
            paper_id=paper_id,
            module=module,
            title=title,
            content=answer
        )
        report = self.reports.create(
            db=db,
            user_id=user.id,
            paper_id=paper_id,
            report_type=report_type,
            title=title,
            content=answer
        )
        return ResponseFormatter.success(
            output_id=output.id,
            report_id=report.id,
            paper_id=paper_id,
            title=title,
            content=answer,
            version=output.version,
            cached=False
        )