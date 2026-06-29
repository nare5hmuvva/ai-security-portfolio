# Day 4 — LLM Deployment Architecture Diagram

**Artifact:** `LLM_Ollama.png`  
**Tool:** draw.io (app.diagrams.net)

## What This Diagram Shows

A security-focused architecture diagram of my local Ollama LLM deployment, including:

- **Trust zones:** Client Zone (Mac .12), Server Zone (Windows .102), LAN Untrusted Zone
- **Data flows:** HTTP / No TLS, No Auth between client and server
- **Full stack:** Client → App Server (:11434) → Ollama Model → RTX 2080 GPU
- **Attack entry points:** Labelled with OWASP LLM references

## Architecture Layers

| Layer | Component | Details |
|-------|-----------|---------|
| Client | Mac Machine | Postman / Python scripts |
| Network | LAN 192.168.29.x | Untrusted, unencrypted |
| API | Ollama :11434 | No auth, no TLS, no rate limiting |
| Model | llama3.2:latest | 3.2B Q4_K_M |
| Infrastructure | RTX 2080 8GB | GPU inference |

## Security Gaps Identified

| Gap | OWASP Ref | Risk |
|-----|-----------|------|
| Plain HTTP — no TLS in transit | LLM06 | Prompt/response interception on LAN |
| No authentication on API | LLM06 | Any LAN device can query the model |
| No input sanitisation | LLM01 | Prompt injection undetected |
| No rate limiting | LLM04 | DoS / resource exhaustion |
| Model weights unverified | LLM05 | Supply chain risk |
| No audit logging | LLM06 | No forensic trail |

## Key Learning

A trust boundary is where two systems with different trust levels communicate.
Every arrow crossing a boundary is a potential attack vector.
An architect's job is to specify what controls sit at each boundary before the system ships.
