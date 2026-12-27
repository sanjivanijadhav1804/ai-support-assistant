from fastapi import APIRouter, HTTPException
import logging

from app.models.schemas import (
    AskRequest,
    AskResponse,
    SummarizeRequest,
    SummarizeResponse,
    AskWithContextRequest
)
from app.services.llm import call_llm
from app.services.prompts import (
    QA_PROMPT_TEMPLATE,
    SUMMARY_PROMPT_TEMPLATE,
    CONTEXT_QA_PROMPT_TEMPLATE
)

router = APIRouter(prefix="/ai", tags=["AI"])
logger = logging.getLogger(__name__)


@router.post("/ask", response_model=AskResponse)
async def ask_question(request: AskRequest):
    """Ask the AI assistant a question."""
    try:
        prompt = QA_PROMPT_TEMPLATE.format(question=request.question)
        answer = call_llm(prompt)
        return AskResponse(answer=answer)
    except Exception as e:
        logger.error(f"Error in ask_question: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to process question")


@router.post("/summarize", response_model=SummarizeResponse)
async def summarize_text(request: SummarizeRequest):
    """Summarize the provided text."""
    try:
        prompt = SUMMARY_PROMPT_TEMPLATE.format(text=request.text)
        summary = call_llm(prompt)
        return SummarizeResponse(summary=summary)
    except Exception as e:
        logger.error(f"Error in summarize_text: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to summarize text")


@router.post("/ask-with-context", response_model=AskResponse)
async def ask_with_context(request: AskWithContextRequest):
    """Ask a question with optional context."""
    try:
        # Use context if provided, otherwise use basic QA prompt
        if request.context:
            prompt = CONTEXT_QA_PROMPT_TEMPLATE.format(
                context=request.context,
                Question=request.question
            )
        else:
            prompt = QA_PROMPT_TEMPLATE.format(question=request.question)
        
        answer = call_llm(prompt)
        return AskResponse(answer=answer)
    except Exception as e:
        logger.error(f"Error in ask_with_context: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to process question with context")