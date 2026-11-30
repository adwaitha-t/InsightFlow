
import pandas as pd
from fastapi import APIRouter, UploadFile, File, HTTPException, Form
from sqlalchemy.orm import Session
from io import BytesIO

from app.analytics import (
    calculate_total_sales,
    calculate_total_profit,
    calculate_average_sales,
    calculate_total_records,
    fill_missing_values,
    calculate_sales_by_region,
    calculate_sales_by_product,
    calculate_sales_by_category,
    calculate_top_products
)

from app.database import engine
from app.models import UploadedDataset


router = APIRouter()


@router.post("/upload")
async def upload_dataset(
    file: UploadFile = File(...),
    clean_missing: bool = Form(False),
    remove_duplicates: bool = Form(False)
):

    # 1. Validate file format
    if not file.filename.lower().endswith((".csv", ".xlsx")):
        raise HTTPException(
            status_code=400,
            detail="Only CSV and Excel files are allowed"
        )

    try:
        # 2. Read uploaded file
        contents = await file.read()

        if file.filename.lower().endswith(".csv"):
            df = pd.read_csv(BytesIO(contents))
        else:
            df = pd.read_excel(BytesIO(contents))

        # 3. Capture original data quality information
        original_missing_values = {
            str(column): int(count)
            for column, count in df.isnull().sum().items()
        }

        original_duplicate_rows = int(df.duplicated().sum())

        # 4. Clean missing values if requested
        if clean_missing:
            df = fill_missing_values(df)

        # 5. Remove duplicate rows if requested
        if remove_duplicates:
            df = df.drop_duplicates().copy()

        # 6. Calculate remaining missing values
        missing_values = {
            str(column): int(count)
            for column, count in df.isnull().sum().items()
        }

        # 7. Identify data types
        data_types = df.dtypes.astype(str).to_dict()

        # 8. Calculate data quality report
        total_cells = len(df) * len(df.columns)
        total_missing_values = sum(missing_values.values())

        completeness = (
            ((total_cells - total_missing_values) / total_cells) * 100
            if total_cells > 0 else 100
        )

        data_quality_report = {
            "total_rows": int(len(df)),
            "total_columns": int(len(df.columns)),
            "total_missing_values": int(total_missing_values),
            "duplicate_rows_removed": (
                original_duplicate_rows - int(df.duplicated().sum())
            ),
            "remaining_duplicate_rows": int(df.duplicated().sum()),
            "data_completeness_percentage": round(completeness, 2)
        }

        # 9. Generate dataset preview
        preview_df = df.head(5)

        preview = preview_df.astype(object).where(
            pd.notna(preview_df), None
        ).to_dict(orient="records")

        # 10. Perform analytics
        sales_by_region = calculate_sales_by_region(df)
        sales_by_product = calculate_sales_by_product(df)
        sales_by_category = calculate_sales_by_category(df)
        top_products = calculate_top_products(df)

        total_sales = calculate_total_sales(df)
        total_profit = calculate_total_profit(df)
        average_sales = calculate_average_sales(df)
        total_records = calculate_total_records(df)

        # 11. Save dataset information to SQL Server
        with Session(engine) as session:
            new_dataset = UploadedDataset(
                filename=file.filename,
                total_rows=int(len(df)),
                total_columns=int(len(df.columns))
            )

            session.add(new_dataset)
            session.commit()

        # 12. Return API response
        return {
            "filename": file.filename,
            "rows": int(len(df)),
            "columns": list(df.columns),
            "preview": preview,
            "original_missing_values": original_missing_values,
            "missing_values": missing_values,
            "duplicate_rows": original_duplicate_rows,
            "duplicates_removed": remove_duplicates,
            "remaining_duplicate_rows": int(df.duplicated().sum()),
            "data_types": data_types,
            "missing_values_cleaned": clean_missing,
            "data_quality_report": data_quality_report,
            "sales_by_region": sales_by_region,
            "sales_by_product": sales_by_product,
            "sales_by_category": sales_by_category,
            "top_products": top_products,
            "total_sales": total_sales,
            "total_profit": total_profit,
            "average_sales": average_sales,
            "total_records": total_records
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Could not process file: {str(e)}"
        )
