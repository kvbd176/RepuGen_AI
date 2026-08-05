from sqlalchemy.orm import Session
from app.models.user import User
from app.ai.ai_analysis_service import AIAnalysisService

class EvolutionService:
    def __init__(self):
        self.ai = AIAnalysisService()

    def generate(self,db: Session,user: User,paper_id: int):
        result = self.ai.generate(
            db=db,
            user=user,
            paper_id=paper_id,
            module="research_evolution",
            title="Research Evolution Timeline",
            report_type="RESEARCH_EVOLUTION",
            retrieval_query=(
                "Research evolution timeline, "
                "previous approaches, current methods "
                "and future directions."
            ),
            top_k=15
        )
        return result