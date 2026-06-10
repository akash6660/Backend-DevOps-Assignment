from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
import os

from app.db.database import get_db
from app.db.models import Job, Transaction, JobSummary

from app.tasks.worker import process_csv

router = APIRouter()

UPLOAD_DIR = "uploads"

os.makedirs(
    UPLOAD_DIR,
    exist_ok=True
)


@router.post("/upload")
async def upload_csv(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    if not file.filename.endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Only CSV files are allowed"
        )

    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    job = Job(
        filename=file.filename,
        status="PENDING"
    )

    db.add(job)
    db.commit()
    db.refresh(job)

    # Send job to Celery
    process_csv.delay(
        job.id,
        file_path
    )

    return {
        "job_id": job.id,
        "status": "PENDING",
        "filename": file.filename
    }


@router.get("/")
def get_all_jobs(
    db: Session = Depends(get_db)
):

    jobs = db.query(Job).all()

    return jobs


@router.get("/{job_id}/status")
def get_job_status(
    job_id: int,
    db: Session = Depends(get_db)
):

    job = db.query(Job).filter(
        Job.id == job_id
    ).first()

    if not job:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    return {
        "job_id": job.id,
        "filename": job.filename,
        "status": job.status,
        "raw_rows": job.row_count_raw,
        "clean_rows": job.row_count_clean,
        "error": job.error_message
    }


@router.get("/{job_id}/results")
def get_results(
    job_id: int,
    db: Session = Depends(get_db)
):

    job = db.query(Job).filter(
        Job.id == job_id
    ).first()

    if not job:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    transactions = (
        db.query(Transaction)
        .filter(Transaction.job_id == job_id)
        .all()
    )

    summary = (
        db.query(JobSummary)
        .filter(JobSummary.job_id == job_id)
        .first()
    )

    return {
        "job": {
            "id": job.id,
            "filename": job.filename,
            "status": job.status
        },
        "transaction_count": len(transactions),
        "summary": {
            "total_spend_inr":
                summary.total_spend_inr if summary else 0,
            "total_spend_usd":
                summary.total_spend_usd if summary else 0,
            "anomaly_count":
                summary.anomaly_count if summary else 0,
            "risk_level":
                summary.risk_level if summary else "",
            "narrative":
                summary.narrative if summary else ""
        }
    }