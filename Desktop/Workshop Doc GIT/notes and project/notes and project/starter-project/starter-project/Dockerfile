# 1. Start from an official Python image
FROM python:3.11-slim

# 2. Work inside /app in the container
WORKDIR /app

# 3. Install dependencies first (cached unless requirements change)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy the analysis code
COPY analysis.py .

# 5. Run the analysis when the container starts
CMD ["python", "analysis.py"]
