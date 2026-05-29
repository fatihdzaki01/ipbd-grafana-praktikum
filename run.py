import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",   # lokasi objek FastAPI: file app/main.py, variabel app
        host="0.0.0.0",   # dengarkan semua interface (termasuk dari Docker/LAN)
        port=8000,
        reload=True,      # auto-restart saat kode berubah (berguna saat development)
        log_level="info",
    )