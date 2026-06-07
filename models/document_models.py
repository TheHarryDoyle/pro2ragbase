from pydantic import BaseModel, Field

class Document(BaseModel):
    id : str
    filename: str
    content: str
    source_type: str = "sample"

class DocumentChunk(BaseModel):
    id : str
    document_id: str
    filename: str
    chunk_index: int
    heading: str | None = None
    text: str

class DocumentInfo(BaseModel):
    id : str
    filename: str
    source_type: str = "sample"
    chunk_count: int = 0

class LoadDocumentsResponse(baseModel):
	loaded_documents: int
	loaded_chunks: int
	message: str
     
class DocumentListResponse(BaseModel):
	documents: list[DocumentInfo]
      
class RetrievedChunk(BaseModel):
	chunk_id: str
	document_id: str
	filename: str
	heading: str | None = None
	text: str
	score: float | None = None