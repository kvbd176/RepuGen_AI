from sqlalchemy.orm import Session
from app.models.user import User
from app.ai.ai_analysis_service import AIAnalysisService

class RoadmapService:
    def __init__(self):
        self.ai = AIAnalysisService()

    def generate(self,db: Session,user: User,paper_id: int):
        result = self.ai.generate(
            db=db,
            user=user,
            paper_id=paper_id,
            module="research_roadmap",
            title="Research Roadmap",
            report_type="RESEARCH_ROADMAP",
            retrieval_query=(
                "Analyze the research paper and identify "
                "required knowledge, learning path, "
                "machine learning concepts, programming "
                "skills, implementations and future "
                "research directions."
            ),
            top_k=15
        )
        return result