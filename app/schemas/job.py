from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class JobCreate(BaseModel):
    filename: str


class JobResponse(BaseModel):
    id: int
    filename: str
    status: str
    row_count_raw: int = 0
    row_count_clean: int = 0
    error_message: Optional[str] = None
    created_at: Optional[datetime] = None

    model_config = {
        "from_attributes": True
    }


class JobStatusResponse(BaseModel):
    job_id: int
    filename: str
    status: str
    row_count_raw: int = 0
    row_count_clean: int = 0
    error_message: Optional[str] = None


class JobListResponse(BaseModel):
    id: int
    filename: str
    status: str

    model_config = {
        "from_attributes": True
    }


class SummaryResponse(BaseModel):
    total_spend_inr: float = 0
    total_spend_usd: float = 0
    anomaly_count: int = 0
    risk_level: str = ""
    narrative: str = ""