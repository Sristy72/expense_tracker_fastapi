from sqlalchemy.orm import Session

from models import Category
from schemas.category import CategoryCreate, CategoryUpdate, CategoryPartialUpdate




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


def update_category(
    db: Session,
    category_id: int,
    category_data: CategoryUpdate
):
    category = get_category_by_id(db, category_id)

    if category is None:
        return None

    category_name = category_data.name.strip()

    if not category_name:
        return None

    existing_category = db.query(Category).filter(
        Category.name.ilike(category_name),
        Category.id != category_id
    ).first()

    if existing_category:
        return None

    category.name = category_name
    category.description = category_data.description

    db.commit()
    db.refresh(category)

    return category


def delete_category(db: Session, category_id: int):
    category = get_category_by_id(db, category_id)

    if category is None:
        return False

    if category.expenses:
        return None

    db.delete(category)
    db.commit()

    return True


def partially_update_category(
    db: Session,
    category_id: int,
    category_data: CategoryPartialUpdate
):
    category = get_category_by_id(db, category_id)

    if category is None:
        return None

    update_data = category_data.model_dump(exclude_unset=True)

    if not update_data:
        return False

    if "name" in update_data:
        category_name = update_data["name"].strip()

        if not category_name:
            return False

        existing_category = db.query(Category).filter(
            Category.name.ilike(category_name),
            Category.id != category_id
        ).first()

        if existing_category:
            return False

        update_data["name"] = category_name

    for field, value in update_data.items():
        setattr(category, field, value)

    db.commit()
    db.refresh(category)

    return category
