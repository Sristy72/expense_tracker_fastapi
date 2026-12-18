
from sqlalchemy.orm import Session

from models import Expense
from schemas.expense import ExpenseCreate, ExpenseUpdate
from sqlalchemy import func


def create_expense(db: Session, expense: ExpenseCreate):
    db_expense = Expense(
        title=expense.title,
        amount=expense.amount,
        category=expense.category,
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
    category: str | None = None
):
    query = db.query(Expense)

    if category:
        query = query.filter(Expense.category == category)

    return query.order_by(Expense.id.asc()).offset(skip).limit(limit).all()



def update_expense(
    db: Session,
    expense_id: int,
    expense_data: ExpenseCreate
):
    expense = get_expense_by_id(db, expense_id)

    if expense is None:
        return None

    expense.title = expense_data.title
    expense.amount = expense_data.amount
    expense.category = expense_data.category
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


def partially_update_expense(
    db: Session,
    expense_id: int,
    expense_data: ExpenseUpdate
):
    expense = get_expense_by_id(db, expense_id)

    if expense is None:
        return None

    update_data = expense_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(expense, field, value)

    db.commit()
    db.refresh(expense)

    return expense

