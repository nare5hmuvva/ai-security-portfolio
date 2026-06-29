# AI Security Architect Portfolio

Documenting my hands-on transition from Penetration Testing to AI Security Architecture.

**Timeline:** 90-day intensive | 1–2 hrs/day  
**Background:** Penetration Tester  
**Goal:** AI Security Architect role  
**Lab:** Local Ollama (RTX 2080) + Mac client over LAN  

---

## Portfolio Structure

| Folder | Day | Artifact | Description |
|--------|-----|----------|-------------|
| `day3/` | 3 | `day3_probe.py` | LLM prompt injection probe script against local Ollama |
| `day4/` | 4 | `LLM_Ollama.png` | AI deployment architecture diagram with trust boundaries |
| `day5/` | 5 | `attack_ideas.md` | 13 attacks mapped to OWASP LLM Top 10 + MITRE ATLAS |
| `day6/` | 6 | `owasp_llm_notes.md` | OWASP LLM Top 10 personal notes with real lab examples |

---

## Lab Environment

| Component | Details |
|-----------|---------|
| Local LLM Server | Ollama on Windows (RTX 2080 8GB GPU) |
| Models | llama3.2:latest (3.2B Q4_K_M), gemma4:latest (8B Q4_K_M) |
| Client | Mac accessing Ollama via LAN (192.168.29.x) |
| API Testing | Postman, Python (requests) |
| Diagramming | draw.io |

---

## Week 1 Key Security Findings

From hands-on probing of my local Ollama deployment:

| Finding | Severity | OWASP Ref |
|---------|----------|-----------|
| Ollama API has zero authentication — any LAN user can query the model | High | LLM06 |
| System prompt secrets leaked via direct extraction probe | High | LLM07 |
| Model follows injected instructions appended to every response | High | LLM01 |
| Plain HTTP on LAN — prompts visible to any network sniffer | Medium | LLM06 |
| No rate limiting — model DoS possible from any LAN host | Medium | LLM04 |
| Model weights pulled without digest verification | Medium | LLM05 |

---

## Frameworks Referenced

- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [MITRE ATLAS](https://atlas.mitre.org/)
- [NIST AI Risk Management Framework](https://www.nist.gov/artificial-intelligence)
