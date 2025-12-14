# 1. Base Image: Start with a lightweight version of Python
FROM python:3.9-slim

# 2. Working Directory: Create a folder inside the container
WORKDIR /app

# 3. Copy Dependencies: Move the requirements file into the container
COPY requirements.txt .

# 4. Install Dependencies: Run pip inside the container
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy Code: Move your app code and the saved model into the container
COPY app.py .
COPY model.pkl .

# 6. Expose Port: Tell Docker that the app runs on port 5000
EXPOSE 5000

# 7. Command: Run Gunicorn server
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]