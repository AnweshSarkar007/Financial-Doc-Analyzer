from fastapi import FastAPI, File, UploadFile, Form, HTTPException
import os
import uuid
import asyncio
import traceback

from crewai import Crew, Process
from agents import financial_analyst, verifier, investment_advisor, risk_assessor
from task import (
    analyze_financial_document_task,
    verification,
    investment_analysis,
    risk_assessment,
)
from celery_app import celery_app, run_financial_analysis
from celery.result import AsyncResult

from database import engine
from models import Base

from database import SessionLocal
from models import AnalysisJob

from pydantic import BaseModel
from typing import Optional, Literal
from datetime import datetime

Base.metadata.create_all(bind=engine)


class AnalyzeResponse(BaseModel):
    job_id: str
    status: Literal["queued"]


class JobResponse(BaseModel):
    id: str
    status: Literal["pending", "processing", "completed", "failed"]
    result: Optional[str] = None


class HealthResponse(BaseModel):
    message: str


app = FastAPI(
    title="Financial Document Analyzer API",
    description="""
AI-powered financial document analysis system.

Features:
- Upload PDF financial documents
- Multi-agent financial analysis
- Investment recommendations
- Risk assessment
- Async background processing via Celery
- PostgreSQL job tracking
""",
    version="1.0.0",
)


@app.get(
    "/",
    response_model=HealthResponse,
    tags=["System"],
    summary="Health Check",
    description="Returns API health status.",
)
async def root():
    """Health check endpoint"""
    return {"message": "Financial Document Analyzer API is running"}


@app.post(
    "/analyze",
    response_model=AnalyzeResponse,
    tags=["Analysis"],
    summary="Submit Financial Document for Analysis",
    description="""
Uploads a financial PDF document and queues it for AI analysis.

Processing is asynchronous.
Use the returned job_id to retrieve results.
""",
)
async def analyze_financial_document(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document"),
):
    db = SessionLocal()

    file_id = str(uuid.uuid4())
    file_path = f"data/{file_id}.pdf"

    os.makedirs("data", exist_ok=True)

    with open(file_path, "wb") as f:
        f.write(await file.read())

    job = AnalysisJob(
        id=file_id,
        file_name=file.filename,
        query=query,
        status="pending",
    )

    db.add(job)
    db.commit()
    db.close()

    run_financial_analysis.delay(file_id, query, file_path)

    return {"job_id": file_id, "status": "queued"}


@app.get(
    "/jobs/{job_id}",
    response_model=JobResponse,
    tags=["Analysis"],
    summary="Get Analysis Result",
    description="""
Retrieve the current status and result of a financial analysis job.
""",
)
def get_job(job_id: str):
    db = SessionLocal()
    job = db.query(AnalysisJob).filter(AnalysisJob.id == job_id).first()
    db.close()

    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    return {"id": job.id, "status": job.status, "result": job.result}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
