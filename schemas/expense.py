
from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class CategoryInfo(BaseModel):
    id: int
    name: str
    description: str | None = None

    model_config = ConfigDict(from_attributes=True)


class ExpenseCreate(BaseModel):
    title: str = Field(min_length=1, max_length=150)
    amount: float = Field(gt=0)
    category_id: int
    description: str | None = None
    expense_date: datetime | None = None


class ExpenseUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=150)
    amount: float | None = Field(default=None, gt=0)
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
