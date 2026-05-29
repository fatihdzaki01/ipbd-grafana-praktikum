# =============================================================================
# generator.py — Logika pembuatan dummy data transaksi
# Dipisah dari main.py agar mudah diuji dan dimodifikasi secara independen
# =============================================================================

import uuid
import random
from datetime import datetime, timezone, timedelta

from app.config import (
    TRANSACTION_COUNT,
    TIMESPAN_DAYS,
    PRODUCTS,
    LOCATIONS,
    REVENUE_LOW_MIN, REVENUE_LOW_MAX,
    REVENUE_MID_MIN, REVENUE_MID_MAX,
    REVENUE_HIGH_MIN, REVENUE_HIGH_MAX,
)


def _generate_unique_timestamps(count: int) -> list[str]:
    now = datetime.now(timezone.utc)
    total_seconds = TIMESPAN_DAYS * 24 * 3600
    interval = total_seconds / count
    timestamps = []

    for i in range(count):
        t = now - timedelta(seconds=i * interval)
        timestamps.append(t.isoformat())

    return timestamps


def _determine_revenue_tier(index: int) -> tuple[int, int]:
    
    if index % 5 == 0:
        # Tier RENDAH — index 0, 5, 10, 15, 20, 25, 30, 35, 40, 45
        return (REVENUE_LOW_MIN, REVENUE_LOW_MAX)
    elif index % 7 == 0:
        # Tier TINGGI — index 7, 14, 21, 28, 35, 42, 49
        # (index % 5 lebih diprioritaskan, jadi 35 sudah masuk tier rendah)
        return (REVENUE_HIGH_MIN, REVENUE_HIGH_MAX)
    else:
        # Tier NORMAL — mayoritas transaksi
        return (REVENUE_MID_MIN, REVENUE_MID_MAX)


def generate_transactions() -> list[dict]:

    # Buat semua timestamp unik terlebih dahulu
    timestamps = _generate_unique_timestamps(TRANSACTION_COUNT)

    transactions = []

    for i in range(TRANSACTION_COUNT):
        # Pilih produk secara siklus (bukan random) agar distribusi merata
        product = PRODUCTS[i % len(PRODUCTS)]

        # Tentukan rentang revenue berdasarkan tier
        rev_min, rev_max = _determine_revenue_tier(i)

        # Generate revenue: random dalam rentang tier, dibulatkan ke ribuan
        revenue = random.randint(rev_min // 1000, rev_max // 1000) * 1000

        # Pilih lokasi secara siklus
        location = LOCATIONS[i % len(LOCATIONS)]

        transaction = {
            # UUID v4 — unik secara global, tidak akan tabrakan antar request
            "transaction_id": str(uuid.uuid4()),

            # Timestamp ISO-8601 unik (sudah dijamin oleh _generate_unique_timestamps)
            "timestamp": timestamps[i],

            # Detail produk
            "product_name": product["name"],
            "category":     product["category"],

            # Quantity antara 1-5 unit
            "quantity": random.randint(1, 5),

            # Revenue dalam Rupiah (sudah sesuai tier)
            "revenue_idr": revenue,

            # Lokasi pengiriman
            "location": location,
        }

        transactions.append(transaction)

    return transactions