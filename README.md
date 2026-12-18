# ShiftLedger

[Live demo](https://shiftledger-f9y6.onrender.com/) · [API documentation](https://shiftledger-f9y6.onrender.com/docs)

Select **Use language model** and run the example. On 18 December 2026 the hosted model flagged MX-31 while keywords flagged no tickets. Both reports were retrieved unchanged from MySQL. Verified the AI form in Chrome. This is a demonstration case, not an independent accuracy evaluation. The free service may sleep and reports reset on restart.
Help shift leads spot tickets described as both finished and unfinished, with original statements beside each decision.

![Browser run](demo.png)

## Local setup
Python 3.12 and MySQL 8. Create an empty database with `CREATE DATABASE shiftledger;`. Give a dedicated account CREATE, INSERT and SELECT on that database. Copy .env.example to .env and set DB_USER and DB_PASSWORD. For AI mode, run Ollama locally with llama3.2 installed (ollama pull llama3.2). MODEL_URL must point to its native generate endpoint. Keyword mode works independently.

```
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python -m unittest
python -m uvicorn main:app --port 8212
```
Open http://127.0.0.1:8212/ or /docs for Swagger. Tests insert synthetic reports. Dockerfile exposes 7860. The demo container starts its own temporary MySQL instance and a quantized SmolLM2-135M-Instruct model via llama.cpp. No external inference credentials required. Reports disappear on restart. The local Ollama scores below do not describe hosted inference.

## Architecture
```
Browser form or JSON → FastAPI validation → core.analyze → keywords or LangChain → local Ollama
                                           ↓
                                 report → MySQL → UUID lookup
```
Split ticket IDs from notes. A regex assigns a baseline. For model mode, classify_one builds a LangChain prompt, generate posts to Ollama with a JSON schema, and Pydantic checks the single label. Questions ending in ? bypass the model. Python groups labels by ticket. Only a done and open pair triggers mixed status. Evidence comes directly from input. A later update may legitimately supersede an earlier one.

POST /runs with `{"data":"MX-1 done\nMX-1 pending","ai":false}` returns id and report including “Mixed status tickets” = 1. GET /runs/{id} returns that report. Each run stores a JSON snapshot, a random ID and creation time. No user accounts. Anyone with a report link can retrieve it. Use fictional data. Add authentication, quotas and retention before shared use.

## Local verification
Five unittest methods passed including real MySQL round-trip, form submission, invalid data and outage simulation. Edge submitted the example and checked horizontal fit at 390px. Flagged MX-31 where keywords missed the second statement. Hybrid labels matched 4/4 intended states versus 3/4 keywords on the tuned example. One local API call took 3.76 seconds with Llama 3.2. Batch output initially omitted a label, so inference now runs per statement. A misclassified question led to a deterministic question-mark guard. These are development examples, not accuracy estimates.

## Differentiation after testing
Compared with keywords the demo exposes an additional mixed ticket with line evidence. No inference of chronology, identity or intent beyond explicit ticket grouping. Model errors and prompt injection remain possible. Meaningful improvement over the tested baseline only. See [research notes](Research.md) and [interview guide](Interview.md).


