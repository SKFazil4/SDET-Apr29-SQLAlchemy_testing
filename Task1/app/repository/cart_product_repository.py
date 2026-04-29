from sqlalchemy import select, insert, delete
from sqlalchemy.orm import Session
from app.db.models.cart_product import CartProduct


# -------------------------
# CREATE (link product to cart)
# -------------------------
def create_cart_product_db(session: Session, cart_id: int, product: dict):
    stmt = select(CartProduct).where(
        CartProduct.cart_id == cart_id,
        CartProduct.product_id == product["id"]
    )

    existing = session.execute(stmt).scalar_one_or_none()

    if existing:
        return existing

    stmt = insert(CartProduct).values(
        cart_id=cart_id,
        product_id=product["id"],
        quantity=product["quantity"],
        total=product["total"],
        discount_percentage=product["discountPercentage"],
        discounted_total=product["discountedTotal"]
    ).returning(CartProduct)

    result = session.execute(stmt)
    session.commit()
    return result.scalar_one()


# -------------------------
# READ
# -------------------------
def get_cart_products_by_cart_id_db(session: Session, cart_id: int):
    stmt = select(CartProduct).where(CartProduct.cart_id == cart_id)
    result = session.execute(stmt).scalars().all()
    return result


def get_cart_product_db(session: Session, cart_id: int, product_id: int):
    stmt = select(CartProduct).where(
        CartProduct.cart_id == cart_id,
        CartProduct.product_id == product_id
    )
    result = session.execute(stmt).scalar_one_or_none()
    return result


# -------------------------
# DELETE
# -------------------------
def delete_cart_products_by_cart_id_db(session: Session, cart_id: int):
    stmt = delete(CartProduct).where(CartProduct.cart_id == cart_id)
    session.execute(stmt)
    session.commit()