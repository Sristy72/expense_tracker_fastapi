
import utils.session
from fastapi import FastAPI

from core.config import settings
from database import Base, engine
from routers.expense import router as expense_router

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
