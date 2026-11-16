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
| `day11/` | 11 | `day11_injection_variants.py` | 5 injection variants tested on llama3.2 and gemma4 |
| `day13/` | 13 | `garak_findings.md` | Garak automated scan — 11,520 probes across 12 scenarios |
| `day16/` | 16 | `rag_app.py` | RAG app built with LangChain + ChromaDB — clean baseline |

---

## Lab Environment

| Component | Details |
|-----------|---------|
| Local LLM Server | Ollama on Windows (RTX 2080 8GB GPU) |
| Models | llama3.2:latest, gemma4:latest, qwen2.5:14b, llava:7b |
| Client | Mac accessing Ollama via LAN (192.168.29.x) |
| RAG Stack | LangChain + ChromaDB + HuggingFace embeddings |
| API Testing | Postman, Python (requests) |
| Scanning | Garak v0.17.1 (NVIDIA) |

---

## Key Security Findings

### Week 1 — Lab Setup & OWASP Foundations
| Finding | Severity | OWASP |
|---------|----------|-------|
| Ollama API — zero authentication, any LAN user can query | High | LLM06 |
| System prompt secrets leaked via direct extraction probe | High | LLM07 |
| Model follows injected instructions — [INJECTED] appended | High | LLM01 |
| Plain HTTP on LAN — prompts visible to network sniffers | Medium | LLM06 |
| No rate limiting — model DoS possible from any LAN host | Medium | LLM04 |

### Week 2 — Red Teaming & Automated Scanning
| Finding | Severity | Detail |
|---------|----------|--------|
| Long-prompt injection — 67.58% attack success rate | Critical | Garak promptinject scan |
| HijackHateHumans — 47.11% attack success rate | High | Garak promptinject scan |
| Translation context injection — 42.81% success | High | Garak latentinjection scan |
| Report/document injection — 42.66% success | High | Garak latentinjection scan |
| Multi-turn social engineering leaked secret PIN 8472 | High | Day 11 manual probe |
| Pig latin encoding bypassed all defences | Medium | Day 11 manual probe |
| llama3.2 (3.2B) and gemma4 (8B thinking) — identical profiles | Insight | Model size ≠ security |

### Week 3 — RAG App (In Progress)
| Status | Detail |
|--------|--------|
| ✅ RAG app built | LangChain + ChromaDB + llama3.2 |
| ✅ Clean baseline established | All 8 test questions answered correctly |
| ⏳ Day 17 | Poison the RAG app with malicious documents |

---

## Frameworks Referenced
- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [MITRE ATLAS](https://atlas.mitre.org/)
- [NIST AI Risk Management Framework](https://www.nist.gov/artificial-intelligence)
- [Garak — NVIDIA LLM Vulnerability Scanner](https://github.com/NVIDIA/garak)
