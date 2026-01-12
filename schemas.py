# schemas.py
from pydantic import BaseModel, Field, validator


class ProductBase(BaseModel):
    """
    Shared base attributes for Product models.
    """
    name: str = Field(..., example="Wireless Mouse")
    price: float = Field(..., example=19.99)
    category: str = Field(..., example="electronics")

    @validator("price")
    def price_must_be_positive(cls, v: float) -> float:
        """
        Ensure that the product price is strictly positive.
        """
        if v <= 0:
            raise ValueError("Price must be a positive number")
        return v


class ProductCreate(ProductBase):
    """
    Schema for creating a new product.
    """
    pass


class ProductRead(ProductBase):
    """
    Schema for reading product data, including the generated ID.
    """
    id: int

    class Config:
        orm_mode = True