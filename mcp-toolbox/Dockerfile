FROM debian:bookworm-slim

WORKDIR /app

COPY . /app

RUN chmod +x /app/toolbox

RUN apt-get update && apt-get install -y \
    ca-certificates \
    libc6 \
    libstdc++6 \
    && rm -rf /var/lib/apt/lists/*

ENV PORT=8080
ENV TOOLBOX_LOG_LEVEL=debug

# CMD ["sh", "-c", "/app/toolbox --tools-file /app/tools.yaml --host 0.0.0.0 --port $PORT"]
CMD ["/app/toolbox", "--address", "0.0.0.0", "--port", "8080", "--tools-file", "/app/tools.yaml"]