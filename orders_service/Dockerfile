FROM python:3.12-slim

WORKDIR /app

# 1️⃣ copiar SOLO requirements primero
COPY requirements.txt .

# 2️⃣ instalar dependencias
RUN pip install --no-cache-dir -r requirements.txt

# 3️⃣ ahora copiar el código
COPY app ./app

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8001"]