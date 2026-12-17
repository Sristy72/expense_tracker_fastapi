
<<<<<<< HEAD
=======
import utils.session
>>>>>>> 5d8c0d17885d19d06931e2e1dfc74c974c3929aa
from fastapi import FastAPI

from core.config import settings
from database import Base, engine
<<<<<<< HEAD
from routers.expense_api import router as expense_router
=======
from routers.expense import router as expense_router
>>>>>>> 5d8c0d17885d19d06931e2e1dfc74c974c3929aa

# Import the model so SQLAlchemy knows about the table.

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    description="An API for managing personal income and expenses.",
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)

app.include_router(expense_router)


@app.get("/")
def root():
    return {"message": "Welcome to Expense Tracker API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
