from models.document_models import Document, DocumentChunk, DocumentInfo

class DocumentRepository:

    def __init__(self):
        self.documents: dict[str, Document] = {}
        self.chunks: dict[str, list[DocumentChunk]] = {}
    
    def save_document (self, document: Document) -> None:
        self.documents[document.id]=document 

    def save_chunks(self, document_id: str, chunks: list[DocumentChunk]) -> None:
        self.chunks[document_id] = chunks

    
    def list_documents (self) -> list[DocumentInfo]:
        results = []
        for document in self.documents.values():
            document_chunks = self.chunks.get(document.id, [])
            results.append(
				DocumentInfo(
					id=document.id,
					filename=document.filename,
					source_type=document.source_type,
					chunk_count=len(document_chunks),
				)
			)

            return results
        
    def get_all_chunks(self) -> list[DocumentChunk]:
        all_chunks = []

        for chunks_for_document in self.chunks.values():
            all_chunks.extend(chunks_for_document)

        return all_chunks
    
    def clear(self) -> None:
        self.documents.clear()
        self.chunks.clear()

    def __del__(self) -> None:
        self.clear()