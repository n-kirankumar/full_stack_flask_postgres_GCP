# -----------------------------
# Stage 1: Build the Flask App
# -----------------------------
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy only requirement files first
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Expose Flask port
EXPOSE 5000

# Environment variables
ENV FLASK_APP=app.py
ENV FLASK_RUN_HOST=0.0.0.0

# Run Flask app
CMD ["python", "app.py"]
