from sqlalchemy.orm import Session
from app.models.user import User
from app.ai.ai_analysis_service import AIAnalysisService

class SummaryService:

    def __init__(self):
        self.ai = AIAnalysisService()

    def generate(self,db: Session,user: User,paper_id: int):
        result = self.ai.generate(
            db=db,
            user=user,
            paper_id=paper_id,
            module="summary",
            title="Paper Summary",
            report_type="SUMMARY",
            retrieval_query=(
                "Summarize the complete research paper "
                "including the research problem, objectives, "
                "methodology, dataset, key results, "
                "contributions, limitations and future work."
            ),
            top_k=15
        )

        if "content" in result:
            result["summary"] = result.pop(
                "content"
            )

        return result