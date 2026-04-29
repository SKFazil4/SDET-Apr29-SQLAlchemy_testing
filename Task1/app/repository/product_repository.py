from sqlalchemy import select, insert, delete
from sqlalchemy.orm import Session
from app.db.models.product import Product


# -------------------------
# CREATE
# -------------------------
def create_product_db(session: Session, product: dict):
    # -------------------------
    # STEP 1: check existence
    # -------------------------
    stmt = select(Product).where(Product.id == product["id"])
    existing = session.execute(stmt).scalar_one_or_none()

    if existing:
        return existing  # already in DB, skip insert

    # -------------------------
    # STEP 2: insert if not exists
    # -------------------------
    stmt = insert(Product).values(
        id=product["id"],
        title=product["title"],
        price=product["price"],
        thumbnail=product["thumbnail"]
    ).returning(Product)

    result = session.execute(stmt)
    session.commit()
    return result.scalar_one()


# -------------------------
# READ
# -------------------------
def get_product_by_id_db(session: Session, product_id: int):
    stmt = select(Product).where(Product.id == product_id)
    result = session.execute(stmt).scalar_one_or_none()
    return result


def get_all_products_db(session: Session):
    stmt = select(Product)
    result = session.execute(stmt).scalars().all()
    return result


# -------------------------
# DELETE
# -------------------------
def delete_product_by_id_db(session: Session, product_id: int):
    stmt = delete(Product).where(Product.id == product_id)
    session.execute(stmt)
    session.commit()