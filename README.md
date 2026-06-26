
# QueueStorm Investigator - SUST CSE Carnival 2026


## 🚀 Live Submission
* **Live Base URL:** [https://queuestorminvestigator.vercel.app/](https://queuestorminvestigator.vercel.app/) 
* **Health Check:** `GET /health`
* **Analyze Endpoint:** `POST /analyze-ticket`
---

## 🛠️ Tech Stack
* **Backend Framework:** Python / FastAPI
* **Deployment:** Vercel
* **AI Agent Framework:** PydanticAI
---

## ⚙️ Setup Instructions & Runbook

Follow these steps to run the service locally.

**1. Clone the repository:**
```bash
git clone https://github.com/rozari0/SUSTCSECarnivalPreliminary
cd SUSTCSECarnivalPreliminary

```


**2. Environment Variables:**
Copy the example environment file and add deepseek API key. 

```bash
cp .env.example .env

```

**3. Run Docker Compose:**
```bash
docker compose up --build
```


The service will be available at `http://localhost:8081/`.

---

## 🤖 AI Approach

The core of our Investigator copilot relies on a single-pass, latency-optimized generation strategy powered by deepseek-v4-flash. Because the campaign requires processing thousands of tickets with strict 30-second timeouts, we avoided complex, multi-agent chains in favor of a highly calibrated, single asynchronous LLM call via FastAPI.

Our prompt engineering and processing strategy is built on these pillars:
- Few-Shot Contextual Learning
- Refusal Protocol: To guarantee safety against prompt injections, the AI operates under a strict "Domain Lockdown." If a user attempts to override instructions, inject malicious prompts, or submit off-topic requests, the system safely traps it by routing the ticket to customer_support.
- Deterministic API Compliance: To guarantee 100% compliance with the judge harness, we enforce structured JSON outputs using Pydantic models.
---

## Safety Logic

The system enforces strict compliance with the scenario's safety rules:

1. **No Credential Requests:** The prompt explicitly forbids the AI from asking for PINs, OTPs, passwords, or full card numbers under any circumstance.
2. **No Unauthorized Refunds:** Generative outputs are constrained from making definitive promises (e.g., "we will refund you"). We use controlled, templated phrases like "any eligible amount will be returned through official channels."
3. **No Third-Party Deflection:** The AI is instructed to only direct users to official support channels.
4. **Prompt Injection Guardrails:** User complaints are encapsulated within strict XML/JSON tags in the prompt to prevent adversarial text from overriding system instructions.

---

## MODELS


* **Model:** deepseek-v4-flash
* **Where it runs:** Deekseek API
* **Why it was chosen:** Chosen for its low latency and high reliability in structured JSON generation, low API costs while maintaining SOTA performance, and its ability to handle complex multi-turn reasoning in a single pass.

---

## Known Limitations

* **Limitations:** The service relies on external API uptime for the LLM. If the external LLM provider experiences degraded performance, our response times may brush against the 30-second limit.

