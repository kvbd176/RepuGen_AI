import json
from pathlib import Path
import faiss
import numpy as np
from app.models.chunk import Chunk
from app.services.embedding_service import generate_embeddings

BASE_DIR = Path(__file__).resolve().parent
INDEX_PATH = BASE_DIR / "faiss.index"
METADATA_PATH = BASE_DIR / "metadata.json"
EMBEDDING_DIM = 384

class FAISSStore:
    def __init__(self):
        INDEX_PATH.parent.mkdir(parents=True,exist_ok=True)
        try:
            if INDEX_PATH.exists():
                self.index = faiss.read_index(str(INDEX_PATH))
            else:
                self.index = faiss.IndexFlatIP(EMBEDDING_DIM)

        except Exception as e:
            print("FAISS index could not be loaded.")
            print(e)
            self.index = faiss.IndexFlatIP(EMBEDDING_DIM)
        if METADATA_PATH.exists():
            with open(METADATA_PATH,"r",encoding="utf-8") as f:
                self.metadata = json.load(f)
        else:
            self.metadata = []
        print("FAISS loaded vectors:",self.index.ntotal)
        print("Metadata entries:",len(self.metadata))
    def add_embedding(self,embedding,chunk_id,paper_id,page):
        vector = np.asarray([embedding],dtype="float32")
        self.index.add(vector)
        self.metadata.append(
            {
                "vector_id": self.index.ntotal - 1,
                "chunk_id": chunk_id,
                "paper_id": paper_id,
                "page": page
            }
        )
    def save(self):
        faiss.write_index(self.index,str(INDEX_PATH))
        with open(METADATA_PATH,"w",encoding="utf-8") as f:
            json.dump(self.metadata,f,indent=4)
        print("FAISS saved:",self.index.ntotal)
    def rebuild(self, db):
        print("Rebuilding FAISS index...")
        if INDEX_PATH.exists():
            INDEX_PATH.unlink()
        if METADATA_PATH.exists():
            METADATA_PATH.unlink()
        self.index=faiss.IndexFlatIP(EMBEDDING_DIM)
        self.metadata=[]
        chunks=(db.query(Chunk).order_by(Chunk.id).all())
        if not chunks:
            self.save()
            return
        texts=[chunk.text for chunk in chunks]
        vectors=generate_embeddings(texts)
        for chunk, vector in zip(chunks, vectors):
            self.add_embedding(
                embedding=vector,
                chunk_id=chunk.id,
                paper_id=chunk.paper_id,
                page=chunk.page
            )
            chunk.embedding_created = True
            chunk.embedding_model = "all-MiniLM-L6-v2"
        self.save()
        db.commit()
        print("FAISS rebuild completed.")
    def search(self,embedding,k=5):
        vector = np.asarray([embedding],dtype="float32")
        scores, indices = self.index.search(vector,k)
        results = []
        for score, idx in zip(scores[0],indices[0]):
            if idx == -1:
                continue
            if idx >= len(self.metadata):
                continue
            item = self.metadata[idx].copy()
            item["score"] = float(score)
            results.append(item)
        return results

    def is_healthy(self):
        if self.index.ntotal == 0:
            return False

        if self.index.ntotal != len(self.metadata):
            return False

        for i, item in enumerate(self.metadata):
            if item["vector_id"] != i:
                return False

        return True

    def rebuild(
        self,
        embeddings
    ):
        import faiss

        self.index = faiss.IndexFlatIP(384)
        self.metadata = []

        for item in embeddings:

            self.index.add(item["embedding"])

            self.metadata.append(
                {
                    "chunk_id": item["chunk_id"],
                    "paper_id": item["paper_id"],
                    "page": item["page"]
                }
            )

        self.save()