from sqlalchemy.orm import Session
from app.models.generated_output import GeneratedOutput

class GeneratedOutputService:
    @staticmethod
    def get_latest_output(
        db: Session,
        paper_id: int,
        module: str,
    ):
        return (
            db.query(GeneratedOutput)
            .filter(
                GeneratedOutput.paper_id == paper_id,
                GeneratedOutput.module == module,
            )
            .order_by(GeneratedOutput.version.desc())
            .first()
        )

    @staticmethod
    def create_output(
        db: Session,
        paper_id: int,
        module: str,
        title: str,
        content: str,
    ):
        latest = GeneratedOutputService.get_latest_output(
            db,
            paper_id,
            module,
        )
        version = 1
        if latest:
            version = latest.version + 1
        output = GeneratedOutput(
            paper_id=paper_id,
            module=module,
            title=title,
            content=content,
            version=version,
            status="completed",
        )
        db.add(output)
        db.commit()
        db.refresh(output)
        return output

    @staticmethod
    def delete_output(
        db: Session,
        output_id: int,
    ):
        output = (
            db.query(GeneratedOutput)
            .filter(
                GeneratedOutput.id == output_id
            )
            .first()
        )
        if not output:
            return None
        db.delete(output)
        db.commit()
        return output