FROM python:3.12-slim
WORKDIR /Khodakivskiy
RUN pip install --upgrade pip
RUN pip install googletrans==3.1.0a0 httpcore==0.9.1 httpx==0.13.3
COPY lab2.py .
CMD ["python", "lab2.py"]
