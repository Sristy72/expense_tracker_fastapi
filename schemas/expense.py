
from datetime import datetime
from pydantic import BaseModel, ConfigDict


# Fields required when creating an expense
class ExpenseCreate(BaseModel):
    title: str
    amount: float
    category: str
    description: str | None = None
    expense_date: datetime | None = None


# Fields returned by the API
class ExpenseResponse(BaseModel):
    id: int
    title: str
    amount: float
    category: str
    description: str | None = None
    expense_date: datetime
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
