
from sqlalchemy.orm import Session

from models import Expense
from schemas.expense import ExpenseCreate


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


<<<<<<< HEAD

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
=======
def get_all_expenses(db: Session):
    return db.query(Expense).all()

>>>>>>> 5d8c0d17885d19d06931e2e1dfc74c974c3929aa

def get_expense_by_id(db: Session, expense_id: int):
    return db.query(Expense).filter(Expense.id == expense_id).first()
