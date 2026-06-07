from fastapi import FastAPI

from routers import health

app = FastAPI(
	title="Secure RAG Support Assistant",
	description="Local-first RAG demo for troubleshooting documents.",
	version="0.1.0",
	docs_url="/docs",
)

app.include_router(health.router)

