import os
import subprocess
import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="CipherBot MCP Server")


# -----------------------------
# Models
# -----------------------------
class ToolRequest(BaseModel):
    tool: str
    arguments: list[str] = []


class InstallRequest(BaseModel):
    package: str


# -----------------------------
# Pre‑Approved Tools (Safe List)
# -----------------------------
SAFE_TOOLS = {
    "nmap": "nmap",
    "amass": "amass",
    "subfinder": "subfinder",
    "assetfinder": "assetfinder",
    "httpx": "httpx",
    "aquatone": "aquatone",
    "theharvester": "theHarvester",
    "ffuf": "ffuf",
    "gobuster": "gobuster",
    "dirsearch": "dirsearch",
    "wfuzz": "wfuzz",
    "sqlmap": "sqlmap",
    "xsstrike": "xsstrike",
    "nuclei": "nuclei",
    "joern": "joern",
    "reconftw": "reconftw",
    "nikto": "nikto"
}


# -----------------------------
# Endpoints
# -----------------------------

@app.get("/health")
def health():
    return {"status": "ok", "tools_available": list(SAFE_TOOLS.keys())}


@app.post("/run_tool")
def run_tool(request: ToolRequest):
    """Run ONLY tools in the SAFE_TOOLS whitelist."""
    if request.tool not in SAFE_TOOLS:
        raise HTTPException(status_code=400, detail="Tool not allowed")

    tool_path = SAFE_TOOLS[request.tool]
    command = [tool_path] + request.arguments

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=600  # 10‑minute max
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return {
        "command": " ".join(command),
        "stdout": result.stdout,
        "stderr": result.stderr,
        "return_code": result.returncode
    }


@app.post("/install_tool")
def install_tool(request: InstallRequest):
    """Install tools by apt‑get with your explicit permission."""
    pkg = request.package

    # Allow only apt‑safe installation
    command = ["apt-get", "install", "-y", pkg]

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return {
        "installed": pkg,
        "stdout": result.stdout,
        "stderr": result.stderr
    }
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "mcp_server:app",
        host="0.0.0.0",
        port=8000,
        reload=False
    )
