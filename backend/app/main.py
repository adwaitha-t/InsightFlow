from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from sqlalchemy.orm import Session

from app.upload import router as upload_router
from app.database import engine
from app.models import UploadedDataset

app = FastAPI(
    title="InsightFlow API",
    description="Business Intelligence Dashboard Platform",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(upload_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to InsightFlow!",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.get("/datasets")
def get_uploaded_datasets():

    with Session(engine) as session:
        datasets = (
            session.query(UploadedDataset)
            .order_by(UploadedDataset.uploaded_at.desc())
            .all()
        )

        return [
            {
                "id": dataset.id,
                "filename": dataset.filename,
                "total_rows": dataset.total_rows,
                "total_columns": dataset.total_columns,
                "uploaded_at": (
                    dataset.uploaded_at.isoformat()
                    if dataset.uploaded_at else None
                )
            }
            for dataset in datasets
        ]
