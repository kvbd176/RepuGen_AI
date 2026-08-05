from sqlalchemy.orm import Session
from app.models.user import User
from app.ai.ai_analysis_service import AIAnalysisService

class LiteratureService:
    def __init__(self):
        self.ai = AIAnalysisService()

    def generate(self,db: Session,user: User,paper_id: int):
        result = self.ai.generate(
            db=db,
            user=user,
            paper_id=paper_id,
            module="literature_review",
            title="Literature Review",
            report_type="LITERATURE_REVIEW",
            retrieval_query=(
                "Summarize the complete research paper "
                "including problem, methodology, dataset, "
                "results, strengths, limitations and future work."
            ),
            top_k=15
        )
        if "content" in result:
            result["review"] = result.pop(
                "content"
            )
        return result