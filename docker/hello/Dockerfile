FROM --platform=linux/amd64 python:3.11-slim

WORKDIR /app

# COPY works like ADD but can't get URLs
COPY app/ .

# CMD runs at run time when container starts
CMD ["python3", "/app/hello.py"] 
