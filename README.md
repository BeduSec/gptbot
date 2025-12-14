# CipherBot MCP Server

A secure MCP (Model Context Protocol) server that lets ChatGPT interact with
selected bug‑bounty tools inside a controlled Kali Linux environment.

This server is designed for **ethical security research**, requires **explicit user approval**, and uses **safe, restricted tool execution**.

---

## 🚀 Features

- Kali Linux environment
- Safe, predefined bug‑bounty tools:
  - nmap, amass, theHarvester, whatweb  
  - nikto, ffuf, gobuster, dirb, wfuzz  
  - sqlmap, nuclei, recon-ng
- ChatGPT can request to run tools via the MCP protocol
- ChatGPT **cannot** run anything without user approval
- Controlled installation of *additional APT packages only*

---

# 📦 Installation

### 1. Build the Docker Image

Run in the project directory:

```bash
docker build -t cipherbot-mcp-server .
