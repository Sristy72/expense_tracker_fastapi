
from datetime import datetime
from pydantic import BaseModel, ConfigDict


class CategoryInfo(BaseModel):
    id: int
    name: str
    description: str | None = None

    model_config = ConfigDict(from_attributes=True)


class ExpenseCreate(BaseModel):
    title: str
    amount: float
    category_id: int
    description: str | None = None
    expense_date: datetime | None = None


class ExpenseUpdate(BaseModel):
    title: str | None = None
    amount: float | None = None
    category_id: int | None = None
    description: str | None = None
    expense_date: datetime | None = None


class ExpenseResponse(BaseModel):
    id: int
    title: str
    amount: float
    category_id: int
    category: CategoryInfo
    description: str | None = None
    expense_date: datetime
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
