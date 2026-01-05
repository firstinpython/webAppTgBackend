import uuid
from pathlib import Path

from fastapi import UploadFile, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.product import Products
from api.schemas.product import ProductCreate, ProductUpdate


MEDIA_DIR = Path("media/products")
ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}


async def create_product_with_image(
    db: AsyncSession,
    name: str,
    description: str | None,
    price: float,
    image: UploadFile | None,
) -> Products:
    """
    Создаёт продукт. Если передан файл image — сохраняет его в media/products
    и записывает путь вида /media/products/<uuid>.<ext> в поле Products.image.
    """
    image_path = None

    if image:
        if image.content_type not in ALLOWED_TYPES:
            raise HTTPException(status_code=400, detail="Only jpeg/png/webp are allowed")

        ext = Path(image.filename).suffix.lower()  # .jpg/.png
        filename = f"{uuid.uuid4().hex}{ext}"
        file_path = MEDIA_DIR / filename

        content = await image.read()
        file_path.write_bytes(content)

        image_path = f"/media/products/{filename}"

    product = Products(
        name=name,
        description=description,
        price=price,
        image=image_path,
    )

    db.add(product)
    await db.commit()
    await db.refresh(product)
    return product


async def all_products(db:AsyncSession) -> list[Products]:
    print("ok")
    res = await db.execute(select(Products))
    print(res)
    return list(res.scalars().all())

async def delete_product(db: AsyncSession, product_id: int) -> None:
    product = await db.get(Products, product_id)
    print(product)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    # если хранишь локальную картинку — удалим файл
    try:
        if product.image and product.image.startswith("/media/"):
            file_path = Path(product.image.lstrip("/"))
            if file_path.exists():
                file_path.unlink()
    except Exception as e:
        print("Failed to delete image file:", e)

    await db.delete(product)
    await db.commit()