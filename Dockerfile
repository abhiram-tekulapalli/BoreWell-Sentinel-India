# Backend image for BoreWell Sentinel India API.
# Build from the repository root:
#   docker build -t borewell-sentinel .
#   docker run -p 8000:8000 borewell-sentinel
#
# The image ships app/, the register bundle under app/reports/ and the
# phase-8 registers under reports/ (the test suite reads those).

FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /srv

COPY requirements.txt ./
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

COPY app ./app
COPY reports ./reports

EXPOSE 8000

CMD ["uvicorn", "backend.main:app", "--app-dir", "app", "--host", "0.0.0.0", "--port", "8000"]
