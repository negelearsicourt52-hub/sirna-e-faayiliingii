FROM python:3.14-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["gunicorn", "--chdir", "fdms_project", "fdms_project.wsgi:application", "--bind", "0.0.0.0:10000"]
