from fastapi import FastAPI, HTTPException
from src.database.database_service import initialize_database,check_database_health
from src.database.database_service import fetch_portfolio_metrics
from src.database.database_service import fetch_default_rate_by_delay
from src.database.database_service import fetch_customer, fetch_default_rate_by_delay_count, fetch_default_rate_by_utilization
import pandas as pd
from api.schemas import CustomerPredictionRequest, CustomerPredictionResponse
from src.models.predict import predict_default


app = FastAPI(
    title="Credit Risk Intelligence API",
    description="""
    API for historical credit portfolio analytics,
    default probability prediction, and risk segmentation.

    **Features:**
    - Portfolio-level credit risk analytics
    - Repayment delay risk segmentation
    - Credit utilization analysis
    - Individual customer lookup
    - Calibrated default probability prediction

    Dataset: UCI Default of Credit Card Clients (2005).
    """,
    version="1.0.0",
    contact={
        "name": "Credit Risk Intelligence Project",
    },
    openapi_tags=[
        {
            "name": "Health",
            "description": "API and database health checks.",
        },
        {
            "name": "Portfolio Analytics",
            "description": "Portfolio-level credit risk metrics.",
        },
        {
            "name": "Customer",
            "description": "Individual customer information.",
        },
        {
            "name": "Prediction",
            "description": "Calibrated default probability predictions.",
        },
    ],
)

engine = initialize_database()

@app.get("/", tags=["Health"])
def root():
    return {
        "message": "Credit Risk Intelligence API is running."
    }

@app.get("/health", tags=["Health"])
def health_check():
    database_status = check_database_health(engine)

    if not database_status:
        raise HTTPException(
            status_code=503,
            detail="Database connection unavailable."
        )

    return {
        "api_status": "healthy",
        "database_status": "connected"
    }


@app.get("/portfolio/summary", tags=["Portfolio Analytics"])
def portfolio_summary():
    try:
        metrics = fetch_portfolio_metrics(engine)

        return {
            "status": "success",
            "portfolio_metrics": metrics
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve portfolio metrics."
        ) from error    

@app.get("/portfolio/default-rate-by-delay", tags=["Portfolio Analytics"])
def default_rate_by_delay():
    try:
        df = fetch_default_rate_by_delay(engine)

        return {
            "status": "success",
            "segments": df.to_dict(orient="records")
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve default rates by delay."
        ) from error

@app.get("/portfolio/default-rate-by-delay-count", tags=["Portfolio Analytics"])
def default_rate_by_delay_count():
    try:
        df = fetch_default_rate_by_delay_count(engine)

        return {
            "status": "success",
            "segments": df.to_dict(orient="records")
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve delay-count risk segments."
        ) from error

@app.get("/portfolio/default-rate-by-utilization", tags=["Portfolio Analytics"])
def default_rate_by_utilization():
    try:
        df = fetch_default_rate_by_utilization(engine)

        return {
            "status": "success",
            "segments": df.to_dict(orient="records")
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve utilization risk segments."
        ) from error

@app.get("/customers/{customer_id}", tags=["Customer"])
def customer_details(customer_id: int):
    if customer_id <= 0:
        raise HTTPException(
            status_code=400,
            detail="Customer ID must be positive."
        )

    try:
        customer = fetch_customer(engine, customer_id)

        if customer.empty:
            raise HTTPException(
                status_code=404,
                detail="Customer not found."
            )

        return {
            "status": "success",
            "customer": customer.iloc[0].to_dict()
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve customer details."
        ) from error
    

@app.post(
    "/predict",
    response_model=CustomerPredictionResponse, 
    tags=["Prediction"]
)
def predict_customer_default(
    request: CustomerPredictionRequest
):
    try:
        customer_data = pd.DataFrame([request.model_dump()])
        prediction = predict_default(customer_data)
        return {
            "status": "success",
            "default_probability": float(
                prediction["DEFAULT_PROBABILITY"].iloc[0]
            ),
            "risk_category": str(
                prediction["RISK_CATEGORY"].iloc[0]
            )
        }
    
    except Exception as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        ) from error

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="An internal error occurred during prediction."
        ) from error