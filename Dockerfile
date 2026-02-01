FROM python:3.9-slim

# Install ONLY Flask
RUN pip install flask

WORKDIR /app
COPY app.py .

# Run standard Python
CMD ["python", "app.py"]
