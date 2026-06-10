import json
import pandas as pd

from app.tasks.celery_app import celery_app

from app.services.cleaner import clean_data
from app.services.anomaly import detect_anomalies
from app.services.summary import generate_summary
from app.services.gemini import categorize_transactions

from app.db.database import SessionLocal
from app.db.models import Job
from app.db.models import Transaction
from app.db.models import JobSummary


@celery_app.task(bind=True)
def process_csv(self, job_id, file_path):

    db = SessionLocal()

    try:

        job = (
            db.query(Job)
            .filter(Job.id == job_id)
            .first()
        )

        job.status = "PROCESSING"

        db.commit()

        # ----------------------
        # CLEAN DATA
        # ----------------------

        df, raw_count, clean_count = clean_data(
            file_path
        )

        job.row_count_raw = raw_count
        job.row_count_clean = clean_count

        db.commit()

        # ----------------------
        # ANOMALY DETECTION
        # ----------------------

        df = detect_anomalies(df)

        # ----------------------
        # GEMINI CATEGORY
        # ----------------------

        if (
            "merchant" in df.columns and
            "category" in df.columns
        ):

            missing = df[
                df["category"]
                .isna()
            ]

            if len(missing) > 0:

                merchants = (
                    missing["merchant"]
                    .tolist()
                )

                gemini_response = (
                    categorize_transactions(
                        merchants
                    )
                )

                print(
                    "Gemini Result:",
                    gemini_response
                )

        # ----------------------
        # SAVE TRANSACTIONS
        # ----------------------

        for _, row in df.iterrows():

            transaction = Transaction(

                job_id=job_id,

                txn_id=str(
                    row.get(
                        "txn_id",
                        ""
                    )
                ),

                date=str(
                    row.get(
                        "date",
                        ""
                    )
                ),

                merchant=str(
                    row.get(
                        "merchant",
                        ""
                    )
                ),

                amount=float(
                    row.get(
                        "amount",
                        0
                    )
                ),

                currency=str(
                    row.get(
                        "currency",
                        ""
                    )
                ),

                category=str(
                    row.get(
                        "category",
                        ""
                    )
                ),

                account_id=str(
                    row.get(
                        "account_id",
                        ""
                    )
                ),

                status=str(
                    row.get(
                        "status",
                        ""
                    )
                ),

                is_anomaly=bool(
                    row.get(
                        "is_anomaly",
                        False
                    )
                ),

                anomaly_reason=str(
                    row.get(
                        "anomaly_reason",
                        ""
                    )
                )
            )

            db.add(transaction)

        db.commit()

        # ----------------------
        # SUMMARY
        # ----------------------

        summary_data = generate_summary(
            df
        )

        summary = JobSummary(

            job_id=job_id,

            total_spend_inr=
            summary_data[
                "total_spend_inr"
            ],

            total_spend_usd=
            summary_data[
                "total_spend_usd"
            ],

            top_merchants=json.dumps(
                summary_data[
                    "top_merchants"
                ]
            ),

            anomaly_count=
            summary_data[
                "anomaly_count"
            ],

            narrative=
            summary_data[
                "narrative"
            ],

            risk_level=
            summary_data[
                "risk_level"
            ]
        )

        db.add(summary)

        job.status = "COMPLETED"

        db.commit()

        return {
            "job_id": job_id,
            "status": "COMPLETED"
        }

    except Exception as e:

        print(e)

        job = (
            db.query(Job)
            .filter(Job.id == job_id)
            .first()
        )

        if job:

            job.status = "FAILED"

            job.error_message = str(e)

            db.commit()

        raise e

    finally:

        db.close()