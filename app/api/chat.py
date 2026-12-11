from fastapi import APIRouter, HTTPException

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.conversation import process_message

router = APIRouter(prefix="/api/v1", tags=["AI Assistant"])


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    try:
        result = await process_message(
            message=request.message,
            tenant_id=request.tenant_id
        )

        return result

    except Exception:
        # Log the full exception internally.
        # Do not expose provider credentials or
        # internal infrastructure details.
        raise HTTPException(
            status_code=502,
            detail="Unable to process AI request"
        )