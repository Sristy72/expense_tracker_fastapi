
import utils.session
import utils.net
import utils.clients
import utils.http_session
import utils.transport
from fastapi import FastAPI

from core.config import settings
from database import Base, engine
from routers.expense_api import router as expense_router
from routers.category_api import router as category_router
from schemas import category

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    description="An API for managing personal income and expenses.",
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)

app.include_router(expense_router)
app.include_router(category_router)
