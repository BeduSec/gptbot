# CipherBot MCP Server

version: 1
type: mcp
name: cipherbot

# MCP entrypoint (the server you run)
command: ["python3", "mcp_server.py"]

# Tools ChatGPT may call
tools:
  - name: run_tool
    description: "Run approved bug‑bounty tools"
    input_schema:
      type: object
      properties:
        tool:
          type: string
        arguments:
          type: array
          items:
            type: string
      required:
        - tool

  - name: install_tool
    description: "Install new apt packages (requires user approval)"
    input_schema:
      type: object
      properties:
        package:
          type: string
      required:
        - package

# Server Info
description: >
  CipherBot MCP Server for ethical hacking & bug bounty research.
  Offers safe access to Kali tools, recon utilities, and controlled
  installation of additional security tools.
