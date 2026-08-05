from sqlalchemy.orm import Session
from app.models.user import User
from app.ai.ai_analysis_service import AIAnalysisService

class GapService:
    def __init__(self):
        self.ai = AIAnalysisService()

    def generate(self,db: Session,user: User,paper_id: int):
        result = self.ai.generate(
            db=db,
            user=user,
            paper_id=paper_id,
            module="research_gap",
            title="Research Gap Analysis",
            report_type="RESEARCH_GAP",
            retrieval_query=(
                "limitations weaknesses future work "
                "research gaps improvements"
            ),
            top_k=15
        )
        if "content" in result:
            result["analysis"] = result.pop("content")
        return result