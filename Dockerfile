# Use an official Python runtime as a parent image
FROM python:3.11-slim

# Set the working directory in the container
WORKDIR /app

# Install system dependencies (ffmpeg is required for mp3 conversion)
RUN apt-get update && \
    apt-get install -y ffmpeg && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Copy the requirements file into the container
COPY requirements.txt .

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# Create a directory for downloads if it doesn't exist
# (Render has ephemeral filesystem, so this is just for the session)
RUN mkdir -p downloads

# Expose the port that the app runs on
# Render sets the PORT environment variable
ENV PORT=10000
EXPOSE 10000

# Define environment variable
ENV FLASK_APP=app.py

# Run the application using Gunicorn
# Bind to 0.0.0.0:$PORT
CMD gunicorn --bind 0.0.0.0:$PORT app:app
