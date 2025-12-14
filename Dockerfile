FROM kalilinux/kali-rolling

ENV DEBIAN_FRONTEND=noninteractive

# Update + essential system tools
RUN apt update && apt install -y \
    python3 \
    python3-pip \
    python3-venv \
    curl \
    git \
    ca-certificates \
    && apt clean

# ---------------------------------------------------
# FAST bug-bounty toolset (installs quickly)
# ---------------------------------------------------
RUN apt update && apt install -y \
    nmap \
    whatweb \
    nikto \
    ffuf \
    gobuster \
    dirb \
    wfuzz \
    sqlmap \
    nuclei \
    && apt clean

# ---------------------------------------------------
# Python venv
# ---------------------------------------------------
RUN python3 -m venv /opt/cipherbot-venv
COPY requirements.txt /opt/requirements.txt
RUN /opt/cipherbot-venv/bin/pip install --upgrade pip && \
    /opt/cipherbot-venv/bin/pip install -r /opt/requirements.txt

# ---------------------------------------------------
# Copy server files
# ---------------------------------------------------
WORKDIR /app
COPY mcp_server.py /app/
COPY chatgpt.md /app/
COPY README.md /app/

RUN chmod +x /app/mcp_server.py

EXPOSE 8000

CMD ["/opt/cipherbot-venv/bin/python3", "/app/mcp_server.py"]

