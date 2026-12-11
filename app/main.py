from fastapi import FastAPI

from app.api.chat import router as chat_router

app = FastAPI(
    title="Network AI Assistant",
    description="AI-powered DHCP, DNS and IPAM assistant",
    version="0.1.0"
)


@app.get("/")
async def root():
    return {
        "application": "Network AI Assistant",
        "status": "running"
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}


app.include_router(chat_router)