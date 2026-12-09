from pydantic import BaseModel, Field

class CustomerPredictionRequest(BaseModel):
    LIMIT_BAL: float = Field(gt=0)

    SEX: int = Field(ge=1, le=2)
    EDUCATION: int = Field(ge=0, le=6)
    MARRIAGE: int = Field(ge=0, le=3)
    AGE: int = Field(ge=21, le=79)

    PAY_0: int = Field(ge=-2, le=8)
    PAY_2: int = Field(ge=-2, le=8)
    PAY_3: int = Field(ge=-2, le=8)
    PAY_4: int = Field(ge=-2, le=8)
    PAY_5: int = Field(ge=-2, le=8)
    PAY_6: int = Field(ge=-2, le=8)

    BILL_AMT1: float
    BILL_AMT2: float
    BILL_AMT3: float
    BILL_AMT4: float
    BILL_AMT5: float
    BILL_AMT6: float

    PAY_AMT1: float = Field(ge=0)
    PAY_AMT2: float = Field(ge=0)
    PAY_AMT3: float = Field(ge=0)
    PAY_AMT4: float = Field(ge=0)
    PAY_AMT5: float = Field(ge=0)
    PAY_AMT6: float = Field(ge=0)

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "LIMIT_BAL": 200000,
                    "SEX": 2,
                    "EDUCATION": 2,
                    "MARRIAGE": 1,
                    "AGE": 30,
                    "PAY_0": 0,
                    "PAY_2": 0,
                    "PAY_3": 0,
                    "PAY_4": 0,
                    "PAY_5": 0,
                    "PAY_6": 0,
                    "BILL_AMT1": 50000,
                    "BILL_AMT2": 45000,
                    "BILL_AMT3": 40000,
                    "BILL_AMT4": 35000,
                    "BILL_AMT5": 30000,
                    "BILL_AMT6": 25000,
                    "PAY_AMT1": 5000,
                    "PAY_AMT2": 5000,
                    "PAY_AMT3": 5000,
                    "PAY_AMT4": 5000,
                    "PAY_AMT5": 5000,
                    "PAY_AMT6": 5000
                }
            ]
        }
    }


class CustomerPredictionResponse(BaseModel):
    status: str
    default_probability: float = Field(ge=0, le=1)
    risk_category: str