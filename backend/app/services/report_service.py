from sqlalchemy.orm import Session

from app.models.report import Report
from app.utils.report_parser import parse_sections


class ReportService:

    def create(
        self,
        db: Session,
        user_id: int,
        paper_id: int | None,
        comparison_paper_id: int | None = None,
        report_type: str = "",
        title: str = "",
        content: str = ""
    ):

        sections = parse_sections(content)

        report = Report(
            user_id=user_id,
            paper_id=paper_id,
            comparison_paper_id=comparison_paper_id,
            report_type=report_type,
            title=title,
            content=content,
            sections=sections
        )

        db.add(report)
        db.commit()
        db.refresh(report)

        return report

    def get_all(
        self,
        db: Session,
        user_id: int
    ):

        return (
            db.query(Report)
            .filter(
                Report.user_id == user_id
            )
            .order_by(Report.created_at.desc())
            .all()
        )

    def get_by_id(
        self,
        db: Session,
        user_id: int,
        report_id: int
    ):

        return (
            db.query(Report)
            .filter(
                Report.id == report_id,
                Report.user_id == user_id
            )
            .first()
        )

    def delete(
        self,
        db: Session,
        user_id: int,
        report_id: int
    ):

        report = (
            db.query(Report)
            .filter(
                Report.id == report_id,
                Report.user_id == user_id
            )
            .first()
        )

        if not report:
            return False

        db.delete(report)
        db.commit()

        return True