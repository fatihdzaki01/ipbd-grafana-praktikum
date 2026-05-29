from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.generator import generate_transactions


# --- Inisialisasi aplikasi FastAPI ---
app = FastAPI(
    title="Big Data Monitoring — Transaction API",
    description=(
        "API dummy data transaksi toko online untuk kebutuhan monitoring "
        "dan alerting menggunakan Grafana Infinity Data Source."
    ),
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],       # Untuk production, ganti dengan URL spesifik Grafana
    allow_credentials=False,   # Tidak menggunakan cookie/session
    allow_methods=["GET"],
    allow_headers=["*"],
)


@app.get(
    "/api/v1/transactions",
    summary="Ambil data transaksi toko online",
    response_description="JSON array berisi 50 transaksi unik dengan timestamp berbeda",
)
def get_transactions():
    # generate_transactions() dipanggil fresh setiap request
    # sehingga timestamp selalu relevan dengan waktu sekarang
    return generate_transactions()


# --- Endpoint tambahan: Health Check ---
@app.get("/health", summary="Cek status server")
def health_check():
    """Endpoint sederhana untuk memastikan server berjalan dengan baik."""
    return {"status": "ok", "message": "Server berjalan normal"}


# --- Endpoint root: Informasi API ---
@app.get("/", summary="Informasi API")
def root():
    return {
        "app": "Big Data Monitoring API",
        "version": "1.0.0",
        "endpoints": {
            "transactions": "/api/v1/transactions",
            "health":       "/health",
            "docs":         "/docs",
            "redoc":        "/redoc",
        },
    }