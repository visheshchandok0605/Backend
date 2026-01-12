# routes.py
from typing import List, Optional

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

import schemas
import controllers
from database import get_db

router = APIRouter()


@router.get("/health", summary="Health check")
def health_check() -> dict:
    """
    Health check endpoint.

    Returns a simple JSON payload indicating the API is running.
    """
    return controllers.get_health_status()


@router.get(
    "/products",
    response_model=List[schemas.ProductRead],
    summary="List products (optionally filtered by category)",
)
def list_products(
    category: Optional[str] = None,
    db: Session = Depends(get_db),
):
    """
    List all products in the inventory.

    - If `category` is provided as a query parameter, the results will be
      filtered to only include products from that category.
    """
    return controllers.get_products(db=db, category=category)


@router.get(
    "/products/{id}",
    response_model=schemas.ProductRead,
    summary="Get a single product by ID",
)
def get_product(
    id: int,
    db: Session = Depends(get_db),
):
    """
    Retrieve a single product by its ID.

    Returns 404 if the product does not exist.
    """
    return controllers.get_product_by_id(db=db, product_id=id)


@router.post(
    "/products",
    response_model=schemas.ProductRead,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new product",
)
def create_product(
    product_in: schemas.ProductCreate,
    db: Session = Depends(get_db),
):
    """
    Create a new product.

    Validates that:
    - `name` is provided
    - `category` is provided
    - `price` is positive (validated by Pydantic model)
    """
    return controllers.create_product(db=db, product_in=product_in)

@router.get("/", summary="API root")
def root() -> dict:
    """
    Root endpoint.

    Provides a simple welcome message and guidance.
    """
    return {
        "message": "Welcome to QuickCart Product Inventory API",
        "docs": "/docs",
        "health": "/health",
        "products": "/products"
    }