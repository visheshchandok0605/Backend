# controllers.py
from typing import List, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

import models
import schemas


def get_health_status() -> dict:
    """
    Return a simple health status payload for the API.
    """
    return {"status": "ok"}


def get_products(
    db: Session,
    category: Optional[str] = None,
) -> List[models.Product]:
    """
    Retrieve products from the database.

    - If `category` is provided, return only products matching that category.
    - Otherwise, return all products.
    """
    query = db.query(models.Product)
    if category:
        query = query.filter(models.Product.category == category)
    return query.all()


def get_product_by_id(db: Session, product_id: int) -> models.Product:
    """
    Retrieve a single product by its ID.

    Raise a 404 HTTPException if the product does not exist.
    """
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with id {product_id} not found",
        )
    return product


def create_product(db: Session, product_in: schemas.ProductCreate) -> models.Product:
    """
    Create a new product in the database.

    Assumes the input has already passed Pydantic validation, including
    the positive price constraint.
    """
    product = models.Product(
        name=product_in.name,
        price=product_in.price,
        category=product_in.category,
    )
    db.add(product)
    db.commit()
    db.refresh(product)
    return product