# =============================================================================
# config.py — Konfigurasi terpusat untuk seluruh aplikasi
# Memisahkan konfigurasi dari logika bisnis agar mudah diubah
# =============================================================================

# Jumlah transaksi yang dikembalikan per request
TRANSACTION_COUNT = 200

# Rentang waktu mundur dari sekarang (dalam hari)
TIMESPAN_DAYS = 90

# --- Data master untuk generator dummy ---

PRODUCTS = [
    {"name": "Laptop ASUS VivoBook",    "category": "Elektronik"},
    {"name": "iPhone 15 Pro",           "category": "Elektronik"},
    {"name": "Samsung Galaxy S24",      "category": "Elektronik"},
    {"name": "Headphone Sony WH-1000",  "category": "Elektronik"},
    {"name": "Kemeja Batik Premium",    "category": "Fashion"},
    {"name": "Sepatu Nike Air Max",     "category": "Fashion"},
    {"name": "Tas Kulit Branded",       "category": "Fashion"},
    {"name": "Dress Casual Wanita",     "category": "Fashion"},
    {"name": "Kursi Gaming Ergonomis",  "category": "Furnitur"},
    {"name": "Meja Kerja Minimalis",    "category": "Furnitur"},
    {"name": "Lemari Pakaian 3 Pintu",  "category": "Furnitur"},
    {"name": "Susu Formula Bayi",       "category": "Kebutuhan Bayi"},
    {"name": "Popok Bayi Premium",      "category": "Kebutuhan Bayi"},
    {"name": "Mainan Edukatif Anak",    "category": "Kebutuhan Bayi"},
    {"name": "Buku Masak Nusantara",    "category": "Buku"},
    {"name": "Novel Tere Liye",         "category": "Buku"},
    {"name": "Suplemen Vitamin C",      "category": "Kesehatan"},
    {"name": "Masker KN95",             "category": "Kesehatan"},
    {"name": "Blender Philips",         "category": "Peralatan Dapur"},
    {"name": "Rice Cooker Cosmos",      "category": "Peralatan Dapur"},
]

LOCATIONS = [
    "Jakarta Selatan",
    "Surabaya",
    "Bandung",
    "Medan",
    "Makassar",
    "Semarang",
    "Yogyakarta",
    "Palembang",
    "Denpasar",
    "Balikpapan",
]

# --- Rentang revenue per tier (dalam Rupiah) ---

# Tier RENDAH  : akan memicu alert "revenue di bawah threshold"
REVENUE_LOW_MIN  = 500_000
REVENUE_LOW_MAX  = 4_900_000

# Tier NORMAL  : transaksi biasa, tidak memicu alert
REVENUE_MID_MIN  = 5_000_000
REVENUE_MID_MAX  = 9_900_000

# Tier TINGGI  : akan memicu alert "revenue di atas threshold"
REVENUE_HIGH_MIN = 10_100_000
REVENUE_HIGH_MAX = 25_000_000