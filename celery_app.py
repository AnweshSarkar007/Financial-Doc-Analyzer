from celery import Celery
from crewai import Crew, Process
from agents import financial_analyst, verifier, investment_advisor, risk_assessor
from task import (
    analyze_financial_document_task,
    verification,
    investment_analysis,
    risk_assessment,
)
from database import SessionLocal
from models import AnalysisJob

celery_app = Celery(
    "financial_analyzer",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0",
)

celery_app.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    timezone="UTC",
    enable_utc=True,
)


@celery_app.task
def run_financial_analysis(job_id: str, query: str, file_path: str):
    db = SessionLocal()
    job = db.query(AnalysisJob).filter(AnalysisJob.id == job_id).first()

    try:
        job.status = "processing"
        db.commit()

        financial_crew = Crew(
            agents=[verifier, financial_analyst, investment_advisor, risk_assessor],
            tasks=[
                verification,
                analyze_financial_document_task,
                investment_analysis,
                risk_assessment,
            ],
            process=Process.sequential,
        )

        result = financial_crew.kickoff({"query": query, "file_path": file_path})

        job.status = "completed"
        job.result = str(result)
        db.commit()

    except Exception as e:
        job.status = "failed"
        job.result = str(e)
        db.commit()

    finally:
        db.close()
