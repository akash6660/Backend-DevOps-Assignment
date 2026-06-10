from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import Boolean
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy import Text


from datetime import datetime

from app.db.database import Base


class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)

    filename = Column(String, nullable=False)

    status = Column(String, default="PENDING")

    row_count_raw = Column(Integer, default=0)

    row_count_clean = Column(Integer, default=0)

    error_message = Column(Text, nullable=True)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    completed_at = Column(
        DateTime,
        nullable=True
    )


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)

    job_id = Column(
        Integer,
        ForeignKey("jobs.id")
    )

    txn_id = Column(String)

    date = Column(String)

    merchant = Column(String)

    amount = Column(Float)

    currency = Column(String)

    category = Column(String)

    account_id = Column(String)

    status = Column(String)

    is_anomaly = Column(
        Boolean,
        default=False
    )

    anomaly_reason = Column(Text)

    llm_category = Column(String)

    llm_raw_response = Column(Text)

    llm_failed = Column(
        Boolean,
        default=False
    )


class JobSummary(Base):
    __tablename__ = "job_summaries"

    id = Column(Integer, primary_key=True)

    job_id = Column(
        Integer,
        ForeignKey("jobs.id")
    )

    total_spend_inr = Column(Float)

    total_spend_usd = Column(Float)

    top_merchants = Column(Text)

    anomaly_count = Column(Integer)

    narrative = Column(Text)

    risk_level = Column(String)