import re
import requests
from sqlalchemy.orm import Session
from app.models.paper import Paper
from app.models.chunk import Chunk

class RelatedPaperService:
    OPENALEX_URL = "https://api.openalex.org/works"
    def get_paper_context(self,db: Session,paper_id: int):
        chunks=(db.query(Chunk).filter(Chunk.paper_id == paper_id)
        .order_by(Chunk.page.asc())
        .all()
        )
        if not chunks:
            return ""
        selected_chunks = chunks[:8]
        text_parts = []
        for chunk in selected_chunks:
            if chunk.text:
                text_parts.append(chunk.text.strip())
        text = " ".join(text_parts)
        return text[:10000]

    def clean_text(self,text: str):
        text=re.sub(r"\[PAGE\s+\d+\]"," ",text,flags=re.IGNORECASE)
        text=re.sub(r"\s+"," ",text)
        return text.strip()

    def build_search_queries(self,paper: Paper,context: str):
        context = self.clean_text(context)
        title = self.clean_text(paper.title or "")
        queries = []
        if title:
            queries.append(title[:200])
        words = re.findall(
            r"\b[A-Za-z][A-Za-z-]{3,}\b",
            context.lower()
        )
        stop_words = {
            "this",
            "that",
            "with",
            "from",
            "using",
            "used",
            "were",
            "have",
            "been",
            "their",
            "which",
            "these",
            "those",
            "where",
            "when",
            "what",
            "also",
            "than",
            "into",
            "such",
            "more",
            "most",
            "other",
            "paper",
            "study",
            "research",
            "method",
            "methods",
            "results",
            "based",
            "proposed",
            "approach",
            "model",
            "models",
            "data",
            "dataset"
        }
        word_count = {}
        for word in words:
            if word in stop_words:
                continue
            word_count[word]=word_count.get(word,0)+1
        common_words = sorted(word_count,key=word_count.get,reverse=True)
        keywords = common_words[:8]
        if keywords:
            queries.append(" ".join(keywords[:4]))
            queries.append(" ".join(keywords[:6]))
        if title and keywords:
            queries.append(title[:100] + " " + " ".join(keywords[:3]))
        unique_queries = []
        seen = set()
        for query in queries:
            query = query.strip()
            if not query:
                continue
            normalized = query.lower()
            if normalized in seen:
                continue
            seen.add(normalized)
            unique_queries.append(query[:500])
        return unique_queries

    def search_openalex(self,query: str,limit: int=10):
        params = {
            "search": query,
            "per-page": limit,
            "select": (
                "id,"
                "doi,"
                "title,"
                "publication_year,"
                "authorships,"
                "abstract_inverted_index,"
                "cited_by_count,"
                "primary_location,"
                "open_access"
            )
        }
        try:
            response = requests.get(self.OPENALEX_URL,params=params,timeout=20)
        except requests.RequestException as error:
            print("OpenAlex request error:",error)
            return []
        print(f"OpenAlex query: {query}")
        print(f"OpenAlex status: {response.status_code}")
        if response.status_code != 200:
            print("OpenAlex response:",response.text)
            return []
        data = response.json()
        results = data.get("results",[])
        print(f"OpenAlex results: {len(results)}")
        return results

    def reconstruct_abstract(self,inverted_index):
        if not inverted_index:
            return None
        words = []
        for word, positions in inverted_index.items():
            for position in positions:
                words.append((position,word))
        words.sort(key=lambda item: item[0])
        return " ".join(
            word
            for _, word in words
        )

    def format_paper(self,paper):
        authors = []
        for authorship in paper.get("authorships",[]):
            author = authorship.get("author")
            if not author:
                continue
            name = author.get("display_name")
            if name:
                authors.append({"name": name})
        primary_location=(paper.get("primary_location") or {})
        open_access=(paper.get("open_access") or {})
        return {
            "paper_id": paper.get("id"),
            "title": paper.get("title"),
            "authors": authors,
            "year": paper.get("publication_year"),
            "abstract": self.reconstruct_abstract(paper.get("abstract_inverted_index")),
            "url": primary_location.get("landing_page_url"),
            "citation_count": paper.get("cited_by_count"),
            "is_open_access": open_access.get("is_oa",False),
            "pdf_url": None
        }

    def get_related_papers(self,db: Session,user_id: int,paper_id: int,top_k: int=5):
        print("\n========== RELATED PAPERS ==========")
        paper=(db.query(Paper).filter(
                Paper.id == paper_id,
                Paper.user_id == user_id
            )
            .first()
        )
        if not paper:
            print("ERROR: Paper not found")
            return []
        print("Local paper:",paper.id)
        print("Paper title:",paper.title)
        context = self.get_paper_context(db=db,paper_id=paper_id)
        if not context:
            print("ERROR: No paper content found")
            return []
        queries = self.build_search_queries(paper=paper,context=context)
        print("Generated search queries:")
        for query in queries:
            print(f"  - {query}")
        candidates = {}
        for query in queries:
            results = self.search_openalex(query=query,limit=10)
            for result in results:
                openalex_id = result.get("id")
                if not openalex_id:
                    continue
                if openalex_id not in candidates:
                    candidates[openalex_id]=result
        print("Unique candidates:",len(candidates))
        current_title = (self.clean_text(paper.title or "").lower())
        final_results = []
        seen_titles = set()
        for candidate in candidates.values():
            title = (candidate.get("title") or "").strip()
            if not title:
                continue
            normalized_title=(self.clean_text(title).lower())
            if normalized_title==current_title:
                continue
            if normalized_title in seen_titles:
                continue
            seen_titles.add(normalized_title)
            final_results.append(self.format_paper(candidate))
            if len(final_results) >= top_k:
                break
        print("Final recommendations:",len(final_results))
        print("====================================\n")
        return final_results
