from pydantic import BaseModel, Field


class ProductCreate(BaseModel):
    name:str = Field(min_length=3)
    description:str
    price:float = Field(gt=0)


class ProductUpdate(BaseModel):
    name:str | None = Field(default=None, min_length=3)
    description:str|None = None
    price: float| None = Field(default=None, gt=0)


class AllProducts(BaseModel):
    id:int
    name:str
    description:str|None
    price:float

    class Config:
        from_attributes = True
