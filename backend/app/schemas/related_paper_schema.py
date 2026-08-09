from pydantic import BaseModel

class RelatedPaperAuthor(BaseModel):
    name: str


class RelatedPaperResponse(BaseModel):
    paper_id: str
    title: str
    authors: list[RelatedPaperAuthor]
    year: int | None = None
    abstract: str | None = None
    url: str | None = None
    citation_count: int | None = None
    is_open_access: bool = False
    pdf_url: str | None = None