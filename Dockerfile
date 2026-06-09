FROM python:3.9-slim
WORKDIR /app
COPY script.py /app/
VOLUME ["/data"]
CMD ["python", "script.py"]

