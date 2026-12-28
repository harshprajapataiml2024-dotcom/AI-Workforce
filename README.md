# AI Workforce
Runnable local MVP, not a production autonomous company. 52 role profiles share an OpenAI-compatible model endpoint. CTO hierarchy (38 specialists across five teams), scope-checked delegation, persisted transcripts, bounded calls, budget gate, reviewer loop, approval and draft artifacts are implemented. No external actions, web research, code execution, voice, RAG or LangGraph integration yet. The budget gate checks model estimates, not actual prices. Approval approves a proposal only. All outputs are untrusted drafts.

## Windows PowerShell
```
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
notepad .env
.\.venv\Scripts\python.exe -m uvicorn app:app --host 127.0.0.1 --port 8000
```
Open http://127.0.0.1:8000. The checked Demo mode runs an example workflow without any LLM API calls; it produces explicitly labeled draft proposals, not live AI results. For live mode, uncheck Demo mode. Configure a model currently available in your free-tier provider dashboard and its API key; do not enable billing if zero spend is required. For Ollama use http://localhost:11434/v1 and an installed model name. Free quotas are provider-dependent. The app limits each run to 12 attempted calls, not global provider usage. Never expose this unauthenticated local app publicly. Do not submit sensitive data to cloud models.

Try: Create a business plan for a GATE learning platform with zero paid services. Run meeting, inspect transcript and approve only if appropriate. If model output is invalid or quota exhausted, the run stops. Start a new task after fixing configuration.

## CTO organization (v2)
The 32 additional roles and six original specialist roles report to the CTO, grouped into Software Development (8), AI & Data (10), Quality & Security (6), Infrastructure (5) and Project Delivery & Business Support (9). The last group includes nontechnical functions under the CTO by requested project design; this is not a conventional corporate reporting structure. CEO technical requests route through the CTO. The CTO selects relevant specialists, and specialists can request other CTO specialists. A 12-call per-run cap remains; two turns are reserved for finance and auditing. Role profiles are not independently trained models and do not perform external actions. The UI shows the reporting structure and responsibilities.
