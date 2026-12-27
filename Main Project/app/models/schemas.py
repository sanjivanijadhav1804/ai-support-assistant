from pydantic import BaseModel, Field


class AskRequest(BaseModel):
    question: str = Field(..., min_length=1, description="The question to ask the AI assistant")


class AskResponse(BaseModel):
    answer: str = Field(..., description="The AI-generated answer to the question")


class SummarizeRequest(BaseModel):
    text: str = Field(..., min_length=1, description="The text to summarize")


class SummarizeResponse(BaseModel):
    summary: str = Field(..., description="The AI-generated summary of the text")


class UploadResponse(BaseModel):
    filename: str = Field(..., description="Name of the uploaded file")
    message: str = Field(..., description="Status message")


class AskWithContextRequest(BaseModel):
    question: str = Field(..., min_length=1, description="The question to ask")
    context: str = Field(default="", description="Optional context for answering the question")