from sqlalchemy.orm import Session
from app.models.user import User
from app.ai.ai_analysis_service import AIAnalysisService

class DebateService:
    def __init__(self):
        self.ai = AIAnalysisService()

    def generate(self,db: Session,user: User,paper_id: int):
        result = self.ai.generate(
            db=db,
            user=user,
            paper_id=paper_id,
            module="research_debate",
            title="Research Debate",
            report_type="RESEARCH_DEBATE",
            retrieval_query=(
                "Analyze research objectives, "
                "methodology, contributions, "
                "limitations and criticisms."
            ),
            top_k=12,
            include_pages=True
        )
        return result