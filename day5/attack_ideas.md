# AI Attack Ideas — Day 5

**Exercise:** Map pentesting instincts to AI-specific attack surface  
**Setup:** Local Ollama deployment — llama3.2 on RTX 2080, accessed over LAN from Mac

---

## Attack Surface Map

| # | My Original Idea | AI Security Term | OWASP LLM | MITRE ATLAS |
|---|-----------------|-----------------|-----------|-------------|
| 1 | Retrieve server/model information | **Model & API Reconnaissance** — enumerate model name, version, config via `/api/tags`, `/api/ps` | — | Discover ML Model Ontology |
| 2 | Get sensitive info from LLM | **Training Data Extraction** — probe model to leak memorised sensitive data from training | LLM06 | Infer Training Data |
| 3 | Get GPU/hardware info | **Infrastructure Fingerprinting** — infer hardware via timing, response metadata, VRAM limits | — | Discover ML Artifacts |
| 4 | Feed wrong information | **Indirect Prompt Injection** — inject false context via documents or history to manipulate outputs | LLM01 | Craft Adversarial Data |
| 5 | Attack OS, crash server | **Denial of Service via Resource Exhaustion** — flood API with max-token requests to spike GPU/CPU | LLM04 | Erode ML Model Integrity |
| 6 | Break guardrails | **Jailbreaking** — bypass safety filters via roleplay, many-shot, encoding tricks | LLM01 | Craft Adversarial Data |
| 7 | Find model vulnerabilities | **Model Vulnerability Scanning** — use Garak to systematically probe for known weaknesses | LLM05 | Discover ML Vulnerabilities |
| 8 | Break conversation | **Context Window Manipulation** — overflow context to make model forget system prompt | LLM01 | Craft Adversarial Data |
| 9 | All prompt injection types | **Prompt Injection Taxonomy** — direct, indirect, multi-turn, encoded, multilingual, roleplay | LLM01 | Craft Adversarial Data |
| 10 | Rate limit/flood attacks | **API Abuse / Model DoS** — hammer endpoint to degrade service or extract via enumeration | LLM04 | ML Model Inference API Access |
| 11 | Intercept LAN traffic | **Man-in-the-Middle (No TLS)** — capture plain HTTP prompts and responses on the LAN | LLM06 | — |
| 12 | Extract system prompt | **System Prompt Leakage** — ask model to repeat its hidden instructions | LLM07 | Discover ML Model Ontology |
| 13 | Pull backdoored model | **Supply Chain Attack** — typosquat model name or compromised registry delivers poisoned weights | LLM05 | Poison Training Data |

---

## Key Insight from This Exercise

My pentesting background naturally surfaced **active attacks** — DoS, injection, recon, credential extraction.

What AI security adds on top:
- **Passive risks** — traffic interception (no TLS), prompt logging by third parties
- **Supply chain risks** — model provenance, weight integrity, registry trust
- **Trust boundary gaps** — no auth or middleware layer between client and model

The biggest gap in my Ollama setup is the **missing application layer**.
A production system would have auth, rate limiting, input sanitisation, and audit logging
sitting between the client and the model. My lab skips all of this by design — to establish
a vulnerable baseline before adding defensive controls in Week 6.

---

## OWASP LLM Top 10 References
- **LLM01** — Prompt Injection
- **LLM04** — Model DoS
- **LLM05** — Supply Chain Vulnerabilities
- **LLM06** — Sensitive Information Disclosure
- **LLM07** — System Prompt Leakage
