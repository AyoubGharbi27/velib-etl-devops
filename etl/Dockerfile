FROM python:3.9-slim

WORKDIR /app

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy scripts
COPY fetch_process_load.py .
COPY wait_for_db.py .

# Run the Python wait script as entrypoint
CMD ["python", "wait_for_db.py"]
