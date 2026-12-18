FROM --platform=linux/amd64 python:3.11-slim

WORKDIR /app

# ADD can get files, folders, or URLs
ADD requirements.txt .
# RUN runs a command a build time
RUN pip install --no-cache-dir -r requirements.txt

# COPY works like ADD but can't get URLs
COPY app/ .

# Ensure port is op in container
EXPOSE 8000

# CMD runs at run time when container starts
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"] 
