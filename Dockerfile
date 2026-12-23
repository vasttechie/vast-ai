# 1. Base - slim Python 3.12
FROM python:3.12-slim

# 2. Env vars
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=7500

# 3. Install curl for healthcheck
RUN apt-get update && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/*

# 4. Create NON-ROOT user - security
RUN groupadd -r appgroup && useradd -r -g appgroup -d /app -s /bin/bash appuser

# 5. Workdir
WORKDIR /app

# 6. Copy requirements first for caching
COPY requirements.txt .

# 7. Install deps
RUN pip install --no-cache-dir -r requirements.txt

# 8. Copy code
COPY . .

# 9. Create logs folder, give ownership to appuser
# Without chown, appuser gets Permission Denied and container crashes
RUN mkdir -p /app/vastai_logs && chown -R appuser:appgroup /app

# 10. Switch to non-root
USER appuser

# 11. Expose 7500 - YOUR REQUIRED PORT
EXPOSE 7500

# 12. HEALTHCHECK - Docker pings /health every 30s
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
  CMD curl -f http://localhost:7500/health || exit 1

# 13. Run with Gunicorn - 2 workers
CMD ["gunicorn", "--bind", "0.0.0.0:7500", "--workers", "2", "--timeout", "60", "app:app"]