import os
import sys

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

BASE_DIR = os.path.dirname(os.path.realpath(__file__))
ROOT_DIR = os.path.dirname(BASE_DIR)
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from database import engine, Base
from routers import kategori, produk, pelanggan, transaksi, auth

Base.metadata.create_all(bind=engine)

app = FastAPI(title="API Sistem Penjualan", version="2.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(kategori.router)
app.include_router(produk.router)
app.include_router(pelanggan.router)
app.include_router(transaksi.router)

@app.get("/")
def root():
    return {"message": "API Sistem Penjualan Sederhana - Protected by JWT"}