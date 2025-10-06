# Use official Python 3.10 slim image from Microsoft Container Registry
FROM python:3.11-slim

# Set working directory inside container
WORKDIR /app

# Copy requirements file and install dependencies
COPY requirement.txt .
RUN pip install --no-cache-dir -r requirement.txt`

# Copy your script into container
COPY thumbnail.py .

# Default entrypoint runs the script
ENTRYPOINT ["python", "thumbnail.py"]

#dockerdefualt# ,
  #"experimental": false