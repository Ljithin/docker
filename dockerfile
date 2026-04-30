# Use Python base image
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Copy files
COPY . /app

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Expose ports
EXPOSE 8000
EXPOSE 8501

# Run both FastAPI and Streamlit
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8080"]