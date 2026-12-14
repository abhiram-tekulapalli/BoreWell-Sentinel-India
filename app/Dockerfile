# Backend-only image for a host that deploys just the app/ directory
# (e.g. a container root set to app/). Build with app/ as the build context:
#   docker build -t borewell-api ./app
#   docker run -p 8000:8000 -e ALLOWED_ORIGINS=https://your-frontend.example borewell-api

FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    BOREWELL_DATA_ROOT=/srv

WORKDIR /srv

COPY requirements.txt ../requirements.txt
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r ../requirements.txt

COPY backend ./backend
COPY reports ./reports

EXPOSE 8000

CMD ["uvicorn", "backend.main:app", "--app-dir", ".", "--host", "0.0.0.0", "--port", "8000"]
