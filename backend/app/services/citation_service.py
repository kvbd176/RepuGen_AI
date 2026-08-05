from sqlalchemy.orm import Session
from app.models.user import User
from app.ai.ai_analysis_service import AIAnalysisService

class CitationService:
    def __init__(self):
        self.ai = AIAnalysisService()

    def generate(
        self,
        db: Session,
        user: User,
        paper_id: int
    ):
        return self.ai.generate(
            db=db,
            user=user,
            paper_id=paper_id,
            module="citation_trust_score",
            title="Citation Trust Score",
            report_type="CITATION_TRUST_SCORE",
            retrieval_query=(
                "Evaluate the research paper "
                "quality, methodology, evidence, "
                "dataset, and reliability."
            ),
            top_k=15,
            include_pages=True
        )