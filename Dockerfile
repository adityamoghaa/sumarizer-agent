FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Cloud Run provides PORT env var (default 8080)
ENV PORT=8080
EXPOSE 8080

# Run the ADK agent server
CMD ["python", "main.py"]
