from sqlalchemy.orm import Session
from app.ai.ai_analysis_service import AIAnalysisService
from app.models.user import User

class MentorService:
    def __init__(self):
        self.ai = AIAnalysisService()

    def generate(self,db: Session,user: User,paper_id: int):
        
        result = self.ai.generate(
            db=db,
            user=user,
            paper_id=paper_id,
            module="mentor_guidance",
            title="AI Research Mentor",
            report_type="MENTOR_GUIDANCE",
            retrieval_query=(
                "Analyze this research paper for a researcher. "
                "Find research problem, concepts, methodology, "
                "models, experiments, results, limitations "
                "and possible improvements."
            ),
            top_k=12,
            include_pages=True
        )
        return result