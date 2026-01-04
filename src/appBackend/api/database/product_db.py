from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.product import Products
from api.schemas.product import ProductCreate, ProductUpdate


async def create_product(db:AsyncSession, payload:ProductCreate) -> Products:
    product = Products(**payload.model_dump())
    db.add(product)
    await db.commit()
    await db.refresh(product)
    return product


async def all_products(db:AsyncSession) -> list[Products]:
    res = await db.execute(select(Products))
    return list(res.scalars().all())

async def delete_product(db: AsyncSession, product: Products) -> None:
    await db.delete(product)
    await db.commit()