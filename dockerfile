FROM python:3.8-slim

WORKDIR /app

# Instalar dependências do sistema para mysqlclient
RUN apt-get update && apt-get install -y gcc default-libmysqlclient-dev build-essential pkg-config

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]

