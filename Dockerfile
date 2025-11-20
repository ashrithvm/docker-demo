# 1. Use a lightweight Python base image (Unix-based)
FROM python:3.9-slim

# 2. Set the working directory inside the container to /app
WORKDIR /app

# 3. Copy the requirements file into the container
COPY requirements.txt .

# 4. Install dependencies inside the container (Isolated from your Mac)
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the rest of the application code
COPY . .

# 6. Describe which port the app runs on (Informational)
EXPOSE 5000

# 7. The command to run the application
CMD ["python", "app.py"]