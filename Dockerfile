FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /StuartC195

COPY requirements.txt .
RUN pip install --upgrade pip && pip install -r requirements.txt

# Copy project
COPY . .

# Expose the Django dev server port
EXPOSE 8000

# Apply migrations every time the container starts, then run the server
CMD ["bash", "-lc", "python manage.py makemigrations && python manage.py migrate && python manage.py runserver 0.0.0.0:8000"]
