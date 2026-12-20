
from sqlalchemy.orm import Session

from models import Expense, Category
from schemas.expense import ExpenseCreate, ExpenseUpdate
from sqlalchemy import func
from datetime import datetime


def create_expense(db: Session, expense: ExpenseCreate):
    category = db.query(Category).filter(
        Category.id == expense.category_id
    ).first()

    if category is None:
        return None

    db_expense = Expense(
        title=expense.title,
        amount=expense.amount,
        category=category,
        description=expense.description,
        expense_date=expense.expense_date
    )

    db.add(db_expense)
    db.commit()
    db.refresh(db_expense)

    return db_expense


def get_all_expenses(
    db: Session,
    skip: int = 0,
    limit: int = 10,
    category_id: int | None = None,
    start_date: datetime | None = None,
    end_date: datetime | None = None
):
    query = db.query(Expense)

    if category_id is not None:
        query = query.filter(Expense.category_id == category_id)

    if start_date is not None:
        query = query.filter(Expense.expense_date >= start_date)

    if end_date is not None:
        query = query.filter(Expense.expense_date <= end_date)

    return (
        query
        .order_by(Expense.expense_date.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )



def update_expense(db: Session, expense_id: int, expense_data: ExpenseCreate):
    expense = get_expense_by_id(db, expense_id)

    if expense is None:
        return None

    if not category_exists(db, expense_data.category_id):
        return None

    expense.title = expense_data.title
    expense.amount = expense_data.amount
    expense.category_id = expense_data.category_id
    expense.description = expense_data.description

    if expense_data.expense_date is not None:
        expense.expense_date = expense_data.expense_date

    db.commit()
    db.refresh(expense)

    return expense


def delete_expense(db: Session, expense_id: int):
    expense = get_expense_by_id(db, expense_id)

    if expense is None:
        return None

    db.delete(expense)
    db.commit()

    return expense

def get_expense_by_id(db: Session, expense_id: int):
    return db.query(Expense).filter(Expense.id == expense_id).first()


def get_expense_summary(db: Session):
    total_amount = db.query(
        func.coalesce(func.sum(Expense.amount), 0)
    ).scalar()

    total_expenses = db.query(
        func.count(Expense.id)
    ).scalar()

    category_results = (
        db.query(
            Expense.category,
            func.sum(Expense.amount).label("total")
        )
        .group_by(Expense.category)
        .all()
    )

    highest_expense = (
        db.query(Expense)
        .order_by(Expense.amount.desc())
        .first()
    )

    category_summary = [
        {
            "category": category,
            "total": total
        }
        for category, total in category_results
    ]

    highest_expense_data = None

    if highest_expense:
        highest_expense_data = {
            "id": highest_expense.id,
            "title": highest_expense.title,
            "amount": highest_expense.amount,
            "category": highest_expense.category
        }

    return {
        "total_amount": total_amount,
        "total_expenses": total_expenses,
        "category_summary": category_summary,
        "highest_expense": highest_expense_data
    }



def partially_update_expense(db: Session, expense_id: int, expense_data: ExpenseUpdate):
    expense = get_expense_by_id(db, expense_id)

    if expense is None:
        return None

    update_data = expense_data.model_dump(exclude_unset=True)

    if "category_id" in update_data:
        if not category_exists(db, update_data["category_id"]):
            return None

    for field, value in update_data.items():
        setattr(expense, field, value)

    db.commit()
    db.refresh(expense)

    return expense


def category_exists(db: Session, category_id: int) -> bool:
    return db.query(Category).filter(
        Category.id == category_id
    ).first() is not None