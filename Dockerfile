FROM python:3.12-slim

WORKDIR /bachynskyi

ENV PYTHONUNBUFFERED=1

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "lab2_2.py"]