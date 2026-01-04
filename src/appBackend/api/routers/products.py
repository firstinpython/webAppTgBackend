from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from models.db_depends import get_async_db
from api.schemas.product import ProductCreate, ProductUpdate, AllProducts
from api.database import product_db


router = APIRouter(prefix="/api/products", tags=["products"])



@router.post("", response_model=AllProducts)
async def create(payload: ProductCreate, db: AsyncSession = Depends(get_async_db)):
    return await product_db.create_product(db, payload)


@router.get("", response_model=AllProducts)
async def all_products(db:AsyncSession = Depends(get_async_db)):
    return await product_db.all_products(db)
