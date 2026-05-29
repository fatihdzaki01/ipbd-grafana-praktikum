# Base image: Python 3.12
FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

# Set working directory di dalam container
WORKDIR /app

# Copy file dependency terlebih dahulu
COPY pyproject.toml uv.lock ./

# Install dependencies menggunakan uv
RUN uv sync --frozen --no-cache

# Copy seluruh source code aplikasi
COPY app/ ./app/
COPY run.py .

# Expose port 8000 agar bisa diakses dari luar container
EXPOSE 8000

# Jalankan server menggunakan uv run
CMD ["uv", "run", "python", "run.py"]