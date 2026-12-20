
from sqlalchemy.orm import Session

from models import Category
from schemas.category import CategoryCreate




def create_category(db: Session, category_data: CategoryCreate):
    category_name = category_data.name.strip()

    if not category_name:
        return None

    existing_category = db.query(Category).filter(
        Category.name.ilike(category_name)
    ).first()

    if existing_category:
        return None

    category = Category(
        name=category_name,
        description=category_data.description
    )

    db.add(category)
    db.commit()
    db.refresh(category)

    return category




def get_all_categories(db: Session):
    return db.query(Category).all()


def get_category_by_id(db: Session, category_id: int):
    return db.query(Category).filter(
        Category.id == category_id
    ).first()
