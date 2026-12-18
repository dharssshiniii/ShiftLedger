FROM ghcr.io/ggml-org/llama.cpp:server AS inference
FROM ubuntu:26.04
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends mysql-server-core python3-venv ca-certificates libgomp1 libcurl4t64 curl && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY requirements.txt .
RUN python3 -m venv /opt/env && /opt/env/bin/pip install --no-cache-dir -r requirements.txt
COPY main.py core.py schema.sql start.py ./
COPY --from=inference /app /inference
RUN curl -fL --retry 3 https://huggingface.co/bartowski/SmolLM2-135M-Instruct-GGUF/resolve/main/SmolLM2-135M-Instruct-Q4_K_M.gguf -o /app/model.gguf
ENV LOCAL_INFERENCE=1
RUN LD_LIBRARY_PATH=/inference /inference/llama-server --version
USER 1000
CMD ["/opt/env/bin/python","start.py"]


