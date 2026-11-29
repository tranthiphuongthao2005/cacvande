FROM python:3.11-slim
WORKDIR /app
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
COPY requirements.txt requirements-llm.txt .
RUN pip install --no-cache-dir -r requirements-llm.txt
COPY app/*.py ./app/
USER 10001:10001
CMD ["uvicorn", "app.gemini_package_api:app", "--host", "0.0.0.0", "--port", "8000", "--no-access-log"]
