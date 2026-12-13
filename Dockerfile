# 1. Base Image: Use an official lightweight Python runtime
FROM python:3.11-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Prevent Python from buffering stdout/stderr (crucial for real-time logging)
ENV PYTHONUNBUFFERED=1

# 4. Copy the dependencies file first (optimizes Docker cache layers)
COPY requirements.txt .

# 5. Install the Python packages inside the container
RUN pip install --no-cache-dir -r requirements.txt

# 6. Copy the rest of our application code into the container
COPY . .

# 7. Expose the port the app runs on (informational)
EXPOSE 8000

# 8. Command to start the application when the container launches
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]