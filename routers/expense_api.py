from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from core.dependencies import get_db
from schemas.expense import ExpenseCreate, ExpenseResponse, ExpenseUpdate
from services import expense_service
from datetime import datetime

router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"]
)


@router.post(
    "/",
    response_model=ExpenseResponse,
    status_code=status.HTTP_201_CREATED
)
def create_expense(
        expense: ExpenseCreate,
        db: Session = Depends(get_db)
):
    created_expense = expense_service.create_expense(db, expense)

    if created_expense is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    return created_expense




@router.get(
    "/",
    response_model=list[ExpenseResponse]
)
def get_all_expenses(
    skip: int = 0,
    limit: int = 10,
    category_id: int | None = None,
    start_date: datetime | None = None,
    end_date: datetime | None = None,
    db: Session = Depends(get_db)
):
    if start_date and end_date and start_date > end_date:
        raise HTTPException(
            status_code=400,
            detail="Start date cannot be after end date"
        )

    return expense_service.get_all_expenses(
        db=db,
        skip=skip,
        limit=limit,
        category_id=category_id,
        start_date=start_date,
        end_date=end_date
    )




@router.get("/summary")
def get_expense_summary(db: Session = Depends(get_db)):
    return expense_service.get_expense_summary(db)


@router.get(
    "/{expense_id}",
    response_model=ExpenseResponse
)
def get_expense(
        expense_id: int,
        db: Session = Depends(get_db)
):
    expense = expense_service.get_expense_by_id(db, expense_id)

    if expense is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Expense not found"
        )

    return expense


@router.put(
    "/{expense_id}",
    response_model=ExpenseResponse
)
def update_expense(
        expense_id: int,
        expense_data: ExpenseCreate,
        db: Session = Depends(get_db)
):
    expense = expense_service.update_expense(
        db,
        expense_id,
        expense_data
    )

    if expense is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Expense not found"
        )

    return expense


@router.delete(
    "/{expense_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_expense(
        expense_id: int,
        db: Session = Depends(get_db)
):
    expense = expense_service.delete_expense(db, expense_id)

    if expense is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Expense not found"
        )


@router.patch(
    "/{expense_id}",
    response_model=ExpenseResponse
)
def partially_update_expense(
        expense_id: int,
        expense_data: ExpenseUpdate,
        db: Session = Depends(get_db)
):
    update_data = expense_data.model_dump(exclude_unset=True)

    if not update_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="At least one field must be provided"
        )

    for field, value in update_data.items():
        if value is None and field != "description":
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=f"{field} cannot be null"
            )

    expense = expense_service.partially_update_expense(
        db,
        expense_id,
        expense_data
    )

    if expense is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Expense not found"
        )

    return expense
