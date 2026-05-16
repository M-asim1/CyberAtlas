FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    nmap \
    libpq-dev \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Install Playwright dependencies and Chromium
RUN playwright install --with-deps chromium

COPY . .

CMD ["celery", "-A", "worker", "worker", "--loglevel=info"]
