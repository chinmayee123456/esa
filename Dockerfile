FROM python:3.11-slim
WORKDIR /
COPY . .

CMD ["python", "pow.py"]