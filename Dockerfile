FROM python:3.12-slim
WORKDIR /app
COPY migration.py .
CMD ["python","migration.py","--inject-failure"]
