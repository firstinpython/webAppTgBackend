from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException, Form, File, UploadFile, status
from sqlalchemy.ext.asyncio import AsyncSession

from models.db_depends import get_async_db
from api.schemas.product import ProductCreate, ProductUpdate, AllProducts
from api.database import product_db

from models import Products

router = APIRouter(prefix="/api/products", tags=["products"])



MEDIA_DIR = Path("media/products")
MEDIA_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}


@router.post("", response_model=AllProducts)
async def create(
    name: str = Form(...),
    description: str | None = Form(None),
    price: float = Form(...),
    image: UploadFile | None = File(None),
    db: AsyncSession = Depends(get_async_db),
):
    return await product_db.create_product_with_image(
        db=db,
        name=name,
        description=description,
        price=price,
        image=image
    )
@router.get("", response_model=list[AllProducts])
async def all_products(db:AsyncSession = Depends(get_async_db)):
    return await product_db.all_products(db)

@router.delete("/{product_id}",status_code=200)
async def del_router(product_id:int, db:AsyncSession = Depends(get_async_db)):
    await product_db.delete_product(db, product_id)
    return {"ok":True}