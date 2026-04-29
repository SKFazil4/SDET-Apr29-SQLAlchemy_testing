import requests
from pytest_bdd import given, when, then, scenarios
from sqlalchemy.orm import Session
from pytest import approx
from app.repository.cart_repository import get_cart_by_id_db
from app.repository.cart_product_repository import get_cart_products_by_cart_id_db
from app.repository.product_repository import get_product_by_id_db

scenarios("../features/cart_validation.feature")

#Scenario 1
@given("I fetch cart data from API with id 1")
def api_cart_data(context:dict):
    response = requests.get("https://dummyjson.com/carts/1")
    assert response.status_code == 200
    context["response"] = response.json()


@when("I fetch cart data from database with id 1")
def db_cart_data(session:Session, context:dict):
    cart = get_cart_by_id_db(session, 1)
    products = get_cart_products_by_cart_id_db(session, 1)

    context["cart_data_db"] =  {
        "cart": cart,
        "products": products
    }

@when("I fetch product data from database")
def db_product_data(session:Session, context:dict):
    cart_products = context["cart_data_db"]["products"]
    products_data = {}
    products_id = [p.product_id for p in cart_products]
    for p_id in products_id:
        product = get_product_by_id_db(session, p_id)
        products_data.update({product.id:product})
    context["products_data"] = products_data


@then("cart level data should match")
def validate_cart_level(context:dict):
    api = context["response"]
    db = context["cart_data_db"]["cart"]

    assert db.id == api["id"]
    assert db.total == api["total"]
    assert db.discounted_total == api["discountedTotal"]
    assert db.user_id == api["userId"]
    assert db.total_products == api["totalProducts"]
    assert db.total_quantity == api["totalQuantity"]


@then("product level data should match")
def validate_product_level(context:dict):
    products_data = context["products_data"]
    api_products = context["response"]["products"]
    db_products = context["cart_data_db"]["products"]

    # quick check
    assert len(api_products) == len(db_products)

    # convert DB products into dict for fast lookup
    db_map = {
        p.product_id: p for p in db_products
    }

    for api_p in api_products:
        db_p = db_map.get(api_p["id"])
        p_data = products_data.get(api_p["id"])


        assert db_p is not None

        assert db_p.product_id == api_p["id"]
        assert p_data.title == api_p["title"]
        assert p_data.price == api_p["price"]
        assert db_p.quantity == api_p["quantity"]
        assert db_p.total == api_p["total"]
        assert db_p.discount_percentage == api_p["discountPercentage"]
        assert db_p.discounted_total == api_p["discountedTotal"]


#Scenario 2

@given("I fetch all carts data from API")
def api_all_carts(context: dict):
    response = requests.get("https://dummyjson.com/carts")
    assert response.status_code == 200
    context["api_carts"] = response.json()["carts"]


@when("I fetch all carts data from database")
def db_all_carts(session: Session, context: dict):

    api_carts = context["api_carts"]

    db_cart_map = {}
    db_cart_products_map = {}
    db_product_master_map = {}

    for cart in api_carts:
        cart_id = cart["id"]

        # cart
        db_cart_map[cart_id] = get_cart_by_id_db(session, cart_id)

        # cart products
        db_cart_products = get_cart_products_by_cart_id_db(session, cart_id)
        db_cart_products_map[cart_id] = db_cart_products

        # product master data
        for cp in db_cart_products:
            if cp.product_id not in db_product_master_map:
                db_product_master_map[cp.product_id] = get_product_by_id_db(session, cp.product_id)

    context["db_cart_map"] = db_cart_map
    context["db_cart_products_map"] = db_cart_products_map
    context["db_product_master_map"] = db_product_master_map


@then("all cart level data should match")
def validate_cart_level(context: dict):

    api_carts = context["api_carts"]
    db_cart_map = context["db_cart_map"]

    for api_cart in api_carts:

        db_cart = db_cart_map[api_cart["id"]]
        assert db_cart is not None

        assert db_cart.id == api_cart["id"]
        assert db_cart.user_id == api_cart["userId"]
        assert db_cart.total == approx(api_cart["total"])
        assert db_cart.discounted_total == approx(api_cart["discountedTotal"])
        assert db_cart.total_products == api_cart["totalProducts"]
        assert db_cart.total_quantity == api_cart["totalQuantity"]


@then("all product level data should match")
def validate_product_level(context: dict):

    api_carts = context["api_carts"]
    db_cart_products_map = context["db_cart_products_map"]
    db_product_master_map = context["db_product_master_map"]

    for api_cart in api_carts:

        cart_id = api_cart["id"]

        api_products = api_cart["products"]
        db_cart_products = db_cart_products_map[cart_id]

        api_unique_products = {}
        for p in api_products:
            api_unique_products[p["id"]] = p

        db_map = {p.product_id: p for p in db_cart_products}

        assert len(api_unique_products) == len(db_map)

        for product_id, api_p in api_unique_products.items():

            db_cp = db_map.get(product_id)
            assert db_cp is not None

            assert db_cp.product_id == api_p["id"]
            assert db_cp.quantity == api_p["quantity"]
            assert db_cp.total == approx(api_p["total"])
            assert db_cp.discount_percentage == approx(api_p["discountPercentage"])
            assert db_cp.discounted_total == approx(api_p["discountedTotal"])

            db_product = db_product_master_map.get(product_id)
            assert db_product is not None

            assert db_product.id == api_p["id"]
            assert db_product.title == api_p["title"]
            assert db_product.price == approx(api_p["price"])
            assert db_product.thumbnail == api_p["thumbnail"]