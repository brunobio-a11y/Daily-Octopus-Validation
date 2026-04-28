FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY refresh_sheets.py .
CMD ["python", "refresh_sheets.py"]
