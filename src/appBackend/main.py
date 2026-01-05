from fastapi import FastAPI
from api.routers.products import router as products_router
from fastapi.staticfiles import StaticFiles

app = FastAPI()
app.include_router(products_router)
app.mount("/media", StaticFiles(directory="media"), name="media")
