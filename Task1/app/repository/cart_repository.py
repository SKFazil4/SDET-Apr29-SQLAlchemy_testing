from sqlalchemy import select, insert, delete
from sqlalchemy.orm import Session
from app.db.models.cart import Cart


# -------------------------
# CREATE
# -------------------------
def create_cart_db(session: Session, cart: dict):
    stmt = insert(Cart).values(
        id=cart["id"],
        user_id=cart["userId"],
        total=cart["total"],
        discounted_total=cart["discountedTotal"],
        total_products=cart["totalProducts"],
        total_quantity=cart["totalQuantity"]
    ).returning(Cart)

    result = session.execute(stmt)
    session.commit()
    return result.scalar_one()


# -------------------------
# READ
# -------------------------
def get_cart_by_id_db(session: Session, cart_id: int):
    stmt = select(Cart).where(Cart.id == cart_id)
    result = session.execute(stmt).scalar_one_or_none()
    return result


def get_all_carts_db(session: Session):
    stmt = select(Cart)
    result = session.execute(stmt).scalars().all()
    return result


# -------------------------
# DELETE (useful for cleanup in tests)
# -------------------------
def delete_cart_by_id_db(session: Session, cart_id: int):
    stmt = delete(Cart).where(Cart.id == cart_id)
    session.execute(stmt)
    session.commit()