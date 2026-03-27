FROM python:3.12-slim

WORKDIR /app

COPY . /app
# Important: make Python find your modules
ENV PYTHONPATH=/app

RUN pip install --no-cache-dir -r requirements.txt

ENV PORT=8080

CMD ["python", "agent_app/main.py"]









# FROM python:3.12

# WORKDIR /app

#COPY . .

# RUN pip install --no-cache-dir -r requirements.txt

# RUN chmod +x mcp-toolbox/toolbox

# CMD bash -c "./mcp-toolbox/toolbox --tools-file mcp-toolbox/tools.yaml & uvicorn agent_app.main:app --host 0.0.0.0 --port 8080"
# CMD ["sh", "-c", "nohup ./mcp-toolbox/toolbox --tools-file mcp-toolbox/tools.yaml > toolbox.log 2>&1 & uvicorn agent_app.main:app --host 0.0.0.0 --port 8080"]
# CMD ["sh", "-c", "./mcp-toolbox/toolbox --tools-file mcp-toolbox/tools.yaml & uvicorn agent_app.main:app --host 0.0.0.0 --port 8080"]
# CMD ["sh", "-c", "uvicorn agent_app.main:app --host 0.0.0.0 --port ${PORT:-8080}"]

# CMD ["sh", "-c", "./toolbox --host 0.0.0.0 --port $PORT"]