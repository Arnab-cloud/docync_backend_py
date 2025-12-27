from pydantic import BaseModel, Field


class Change(BaseModel):
    from_: int = Field(alias="from")
    to: int
    insertedText: str


class SyncRequest(BaseModel):
    docId: int
    baseVersion: int
    changes: list[Change]


class SyncResponse(BaseModel):
    success: bool
    newVersion: int
    content: str


class CreateDocumentRequest(BaseModel):
    title: str


class CreateDocumentResponse(BaseModel):
    id: int
    title: str


class RenameDocumentRequest(BaseModel):
    title: str
    id: int


class DocumentResponse(BaseModel):
    id: int
    title: str
    content: str
    version: int
