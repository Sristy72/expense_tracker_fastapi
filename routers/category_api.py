
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from core.dependencies import get_db
from schemas.category import CategoryCreate, CategoryResponse, CategoryUpdate, CategoryPartialUpdate
from services import category_service


router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)


@router.post(
    "/",
    response_model=CategoryResponse,
    status_code=status.HTTP_201_CREATED
)

def create_category(
    category_data: CategoryCreate,
    db: Session = Depends(get_db)
):
    category = category_service.create_category(db, category_data)

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Category already exists"
        )

    return category


@router.get(
    "/",
    response_model=list[CategoryResponse]
)
def get_all_categories(db: Session = Depends(get_db)):
    return category_service.get_all_categories(db)


@router.get(
    "/{category_id}",
    response_model=CategoryResponse
)
def get_category_by_id(
    category_id: int,
    db: Session = Depends(get_db)
):
    category = category_service.get_category_by_id(db, category_id)

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    return category


@router.put(
    "/{category_id}",
    response_model=CategoryResponse
)
def update_category(
    category_id: int,
    category_data: CategoryUpdate,
    db: Session = Depends(get_db)
):
    category = category_service.update_category(
        db, category_id, category_data
    )

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Category not found or category name already exists"
        )

    return category


@router.delete("/{category_id}")
def delete_category(
    category_id: int,
    db: Session = Depends(get_db)
):
    result = category_service.delete_category(db, category_id)

    if result is False:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Cannot delete a category that has linked expenses"
        )

    return {"message": "Category deleted successfully"}



@router.patch(
    "/{category_id}",
    response_model=CategoryResponse
)
def partially_update_category(
    category_id: int,
    category_data: CategoryPartialUpdate,
    db: Session = Depends(get_db)
):
    category = category_service.partially_update_category(
        db, category_id, category_data
    )

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    if category is False:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid or duplicate category name, or no fields provided"
        )

    return category
