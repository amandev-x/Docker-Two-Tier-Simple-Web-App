# Using Python Official Base Image For Project
FROM python:3.9-slim

# Creating Working Directory
WORKDIR /app

COPY requirements.txt .

# Installing require packages for system
RUN pip install --no-cache-dir -r requirements.txt

# Copying Code files
COPY . .

# Running the application
CMD ["python3", "app.py"]
