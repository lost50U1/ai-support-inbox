# Beginner Learning Plan + Project Roadmap

This file has two parts:

- **Part A (this section):** how to learn Python and FastAPI _by_ building this project, with a day-by-day plan for the first 2 weeks.
- **Part B (below):** the full project roadmap (Phases 0-6) with the LLM provider strategy.

**Golden rule:** learn the minimum, build a tiny version, then grow it. Don't start with the full project.

---

# PART A: Beginner Learning Plan

## How to use this plan

- Work **1-2 hours a day**. Consistency beats weekend marathons.
- Tick boxes as you go. Don't skip ahead until a "Done when" is true.
- Type all code yourself. If you use AI help, ask it to explain a line, close it, then rewrite it from memory.
- Make **one change at a time** and run it, so errors are easy to find.
- **Commit to Git** after every working step.
- Keep a `learned.md` file (template at the end of Part A).

**Expected timeline:** about 6-8 weeks at this pace. That is normal for a beginner.

| Weeks | Focus                                  | Matches Part B   |
| ----- | -------------------------------------- | ---------------- |
| 1     | Python basics + FastAPI tutorial       | -                |
| 2     | Tiny to-do API, then "Mini Inbox v0"   | -                |
| 3     | Real project setup, PostgreSQL, Ollama | Phase 0, Phase 1 |
| 4     | LLM provider layer + tests             | Phase 2          |
| 5     | Auth + tenant isolation                | Phase 3          |
| 6     | Polish: Docker, README, CI             | Phase 5          |
| 7-8   | Webhooks (optional, hardest part)      | Phase 4          |

---

## Week 1: Learn the minimum

### Day 1: Setup + Python refresher

- [x] Install Python 3.11+, Git, and VS Code
- [x] Create a folder `learning/` and a virtual environment:
  ```bash
  python -m venv .venv
  source .venv/bin/activate        # Windows: .venv\Scripts\activate
  ```
- [x] Practice: variables, `if`, loops, functions, lists, and dictionaries
- [x] Write a function `greet(name)` that returns a string; run it

**Done when:** you can run a `.py` file and read a basic error message.

### Day 2: Dicts, classes, and errors

- [x] Practice nested dicts and lists (JSON is just this)
- [x] Write a small class `Message` with `text` and `sender`
- [x] Learn `try` / `except` and raise an error on purpose
- [x] Learn `pip install` and `requirements.txt`

**Done when:** you can explain what a dict, a class, and an exception are in your own words.

### Day 3: Type hints and `async` (just the idea)

- [x] Practice type hints: `def add(a: int, b: int) -> int:`
- [x] Read about `async` / `await` and write one tiny `async def` using `asyncio.run()`
- [x] Rule for now: `async` means "this function can wait without blocking everything else"

**Done when:** you can run an async function and understand why it exists. You don't need to master it.

### Day 4: FastAPI tutorial, part 1

- [x] Install: `pip install "fastapi[standard]"`
- [x] Follow the official FastAPI tutorial: first steps, path parameters, query parameters
- [x] Open `/docs` and call your endpoints from the browser

**Done when:** you have a `GET /hello/{name}` endpoint working.

### Day 5: FastAPI tutorial, part 2

- [x] Request body with Pydantic models
- [x] Response models and status codes
- [x] Raise `HTTPException` (for a 404)

**Done when:** you can explain what Pydantic does (validates data automatically).

### Day 6: Practice day

- [x] Redo Days 4-5 **from memory**, without looking at the tutorial
- [x] Write down what you forgot in `learned.md`

### Day 7: Rest or review

- [x] Light review only; commit your work to Git

---

## Week 2: Tiny to-do API, then Mini Inbox v0

### Day 8: Build a to-do API

Practice code (type it, don't paste it):

```python
# main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class TodoIn(BaseModel):
    title: str


todos: list[dict] = []


@app.get("/todos")
def list_todos():
    return todos


@app.post("/todos", status_code=201)
def create_todo(todo: TodoIn):
    item = {"id": len(todos) + 1, "title": todo.title, "done": False}
    todos.append(item)
    return item


@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    for item in todos:
        if item["id"] == todo_id:
            return item
    raise HTTPException(status_code=404, detail="Todo not found")
```

Run it with `fastapi dev main.py` (or `uvicorn main:app --reload`).

- [x] Add `PUT /todos/{id}` to mark one as done
- [x] Add `DELETE /todos/{id}`

**Done when:** all four operations work in `/docs`.

### Day 9: Your first tests

- [x] `pip install pytest httpx`
- [x] Use FastAPI's `TestClient`:

  ```python
  from fastapi.testclient import TestClient
  from main import app

  client = TestClient(app)


  def test_create_todo():
      response = client.post("/todos", json={"title": "learn fastapi"})
      assert response.status_code == 201
      assert response.json()["title"] == "learn fastapi"
  ```

- [x] Write one test for each endpoint, including the 404 case

**Done when:** `pytest` shows all green.

### Day 10: Mini Inbox v0 (mock AI, in memory)

Create a new folder `mini-inbox/`. This is the seed of the real project.

```python
# main.py
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class MessageIn(BaseModel):
    customer: str
    text: str


messages: list[dict] = []


def mock_reply(text: str) -> str:
    return f"Thanks for your message! You said: '{text}'. We'll get back to you soon."


@app.post("/messages", status_code=201)
def create_message(msg: MessageIn):
    item = {
        "id": len(messages) + 1,
        "customer": msg.customer,
        "text": msg.text,
        "draft_reply": mock_reply(msg.text),
        "status": "pending",
    }
    messages.append(item)
    return item


@app.get("/messages")
def list_messages():
    return messages
```

- [x] Run it, send a message from `/docs`, see the draft reply
- [x] Add `POST /messages/{id}/approve` that sets `status` to `"approved"`
- [x] Write 3 tests

**Done when:** a message creates a draft and approving it changes the status.

### Day 11: Save to SQLite

- [x] Learn the basics of SQL: `CREATE TABLE`, `INSERT`, `SELECT`
- [x] Replace the in-memory list with a SQLite database (Python's built-in `sqlite3`, or SQLAlchemy if you feel ready)
- [x] Restart the server and confirm the data is still there

**Done when:** messages survive a restart.

### Day 12: Separate the reply logic

- [x] Move `mock_reply` into its own file `llm.py`
- [x] Create a class `MockProvider` with a method `generate_reply(text)`
- [x] Make `main.py` call the provider instead of the function directly

This is a small version of the provider layer in Part B Phase 2.

**Done when:** you can swap the reply logic without touching the endpoints.

### Day 13: First real AI reply with Ollama

- [x] Install Ollama and pull a small model
- [x] Add `httpx` and call `http://localhost:11434/v1/chat/completions` from a new `OllamaProvider` class
- [x] Choose the provider with an environment variable (`LLM_PROVIDER=mock` or `ollama`)
- [x] Handle the case where Ollama isn't running (return a clear error, don't crash)

**Done when:** a real local AI drafts the reply and `mock` still works.

### Day 14: Review and commit

- [x] Clean up your code and push it to GitHub
- [x] Write a short README: what it does and how to run it
- [x] Update `learned.md`

**Milestone reached:** you now have a working, tested mini version of the project. Move on to Part B.

---

## Weeks 3-8: Follow Part B in this order

- [ ] **Week 3:** Part B Phase 0 + Phase 1 (project structure, PostgreSQL, migrations)
- [ ] **Week 4:** Part B Phase 2 (provider layer, mocked tests for OpenAI and Claude)
- [ ] **Week 5:** Part B Phase 3 (auth and tenant isolation)
- [ ] **Week 6:** Part B Phase 5 (Docker, README, CI)
- [ ] **Weeks 7-8 (optional):** Part B Phase 4 (webhooks)

**If you get stuck on Phase 4:** finish Phases 1-3 and 5 first and call that a solid v1. It is already a strong portfolio project. Come back to webhooks later.

---

## When you're stuck (a simple routine)

1. Read the **last line** of the error message first.
2. Search that line, or ask an AI to explain it (not to rewrite your code).
3. Print the values (`print(variable)`) to see what's really happening.
4. Shrink the problem: delete code until the error disappears, then add it back.
5. Still stuck after 45 minutes? Write the problem down in `learned.md` and take a break. Often the answer comes after rest.

---

## `learned.md` template

Create this file and add a short entry each day:

```markdown
## 2026-MM-DD

## **What I built today:**

## **What broke and how I fixed it:**

## **One thing I learned:**

## **Question for tomorrow:**
```

These notes are valuable later. They give you real examples to use in Upwork proposals and interviews.

---

## Beginner checkpoints (be honest with yourself)

- [x] I can explain what an API endpoint is
- [x] I can write a Pydantic model and use it for a request body
- [x] I can write a test with `TestClient`
- [x] I can read a traceback and find the line that failed
- [x] I can use Git: `add`, `commit`, `push`
- [x] I can run the project from a clean clone using only my README

When all six are ticked, you're ready to take on small Upwork FastAPI tasks.

---

# PART B: Full Project Roadmap

## AI Support Inbox API: TODO

A multi-tenant FastAPI backend. Customer messages arrive via webhook, an LLM drafts a reply, and a human approves, edits, or rejects it.

**Rule for this project:** the LLM layer is provider-agnostic. You develop with free/local providers and the code also works with OpenAI and Claude when someone gives you a key.

---

## The LLM strategy (read this first)

You only need **3 provider classes** to cover everything:

| Provider class                                   | Covers                                                                            | Cost for you                        |
| ------------------------------------------------ | --------------------------------------------------------------------------------- | ----------------------------------- |
| `MockProvider`                                   | Fake replies, no network                                                          | Free, always works                  |
| `OpenAICompatProvider` (configurable `base_url`) | OpenAI, **Ollama (local)**, Groq, OpenRouter, Gemini's OpenAI-compatible endpoint | Free options exist                  |
| `AnthropicProvider`                              | Claude                                                                            | Needs key (tested with mocked HTTP) |

- Develop daily with `MockProvider` (fast, deterministic tests).
- Do "real" tests with **Ollama** (fully free, runs locally) or a free-tier hosted API. Free-tier limits change, so check each provider's current docs.
- The OpenAI and Claude classes are verified with **mocked HTTP responses** (`respx` or `pytest-httpx`), so you can prove they work without paying.

Switching providers is only an `.env` change:

```env
LLM_PROVIDER=mock            # mock | openai_compat | anthropic
LLM_BASE_URL=http://localhost:11434/v1   # Ollama example
LLM_API_KEY=not-needed       # any string for Ollama
LLM_MODEL=llama3.2
LLM_TIMEOUT_SECONDS=30
LLM_MAX_RETRIES=2
```

---

## Phase 0: Setup (half a day)

- [x] Install Python 3.11+, Git, Docker Desktop
- [x] Create repo `ai-support-inbox`, add `.gitignore` (include `.env`, `__pycache__`, `.venv`)
- [x] Create a virtual env and install: `fastapi`, `uvicorn[standard]`, `sqlalchemy`, `alembic`, `psycopg[binary]`, `pydantic-settings`, `python-jose` (or `pyjwt`), `passlib[bcrypt]`, `httpx`
- [x] Install dev tools: `pytest`, `pytest-asyncio`, `respx`, `ruff`
- [x] Create folder structure:

```
app/
  main.py
  config.py
  db.py
  models/        # SQLAlchemy models
  schemas/       # Pydantic schemas
  routers/       # auth.py, conversations.py, webhooks.py, drafts.py
  services/
    llm/
      base.py            # LLMProvider interface
      mock.py
      openai_compat.py
      anthropic.py
      factory.py         # picks provider from config
    security.py
    sender.py            # mock "send reply" service
tests/
alembic/
docker-compose.yml
Dockerfile
.env.example
README.md
```

- [x] Write `config.py` using `pydantic-settings` to load `.env`
- [x] Run a `GET /health` endpoint and open `/docs`

**Done when:** `uvicorn app.main:app --reload` runs and `/health` returns 200.

---

## Phase 1: Database and basic CRUD (1-2 days)

- [x] Start PostgreSQL with Docker Compose
- [x] Models: `Workspace`, `User`, `Conversation`, `Message`, `Draft`
- [x] Every table except `Workspace` has a `workspace_id` column
- [ ] Set up Alembic and create the first migration
- [ ] Draft statuses: `pending`, `approved`, `rejected`, `sent`
- [ ] Write Pydantic schemas (separate Create / Read schemas)
- [ ] `GET /conversations`, `GET /conversations/{id}` (with messages)
- [ ] Use dependency injection for the DB session (`Depends`)

**Done when:** you can create and read conversations in `/docs` and data survives a restart.

---

## Phase 2: LLM provider layer (2 days)

- [ ] `base.py`: abstract class with `async def generate_reply(messages, system_prompt) -> LLMResult`
- [ ] `LLMResult` holds: `text`, `model`, `provider`, `tokens_in`, `tokens_out` (optional)
- [ ] Custom errors: `LLMTimeoutError`, `LLMRateLimitError`, `LLMAuthError`, `LLMBadResponseError`
- [ ] `MockProvider`: returns a canned reply based on the last message (and can simulate failure with a flag)
- [ ] `OpenAICompatProvider`: `POST {base_url}/chat/completions` using `httpx`
  - [ ] Bearer token header
  - [ ] Parse `choices[0].message.content`
  - [ ] Map HTTP 401/429/5xx to your custom errors
- [ ] `AnthropicProvider`: `POST https://api.anthropic.com/v1/messages`
  - [ ] Headers: `x-api-key`, `anthropic-version`
  - [ ] The system prompt is a top-level field, not a message
  - [ ] Parse `content[0].text`
  - [ ] Same error mapping
  - [ ] Check Anthropic's current docs for the version header and model names before you finalize
- [ ] `factory.py`: `get_provider()` reads config and returns the right class
- [ ] Retry with exponential backoff for timeouts / 429 / 5xx (not for 401)
- [ ] Add `POST /dev/test-llm` (dev only) to try the provider quickly

**Tests (no paid keys needed):**

- [ ] Mock provider returns text
- [ ] OpenAI-compat: mocked 200, 401, 429, timeout, and malformed JSON responses
- [ ] Anthropic: same set of mocked responses
- [ ] Factory returns the right class for each `LLM_PROVIDER` value
- [ ] Retry logic stops after `LLM_MAX_RETRIES`

**Real check:** install Ollama, pull a small model, set `LLM_BASE_URL=http://localhost:11434/v1`, and confirm a real reply comes back.

**Done when:** changing only `.env` switches the provider and all tests pass.

---

## Phase 3: Auth and tenant isolation (2 days)

- [ ] `POST /auth/register` (creates a workspace plus the first user)
- [ ] `POST /auth/login` returns a JWT
- [ ] Hash passwords with bcrypt, never store plain text
- [ ] `get_current_user` dependency that reads the JWT
- [ ] **Every** query filters by `current_user.workspace_id`
- [ ] Roles: `admin` and `agent` (admin can invite users)

**Tests (important, clients care about this):**

- [ ] User in workspace A cannot read workspace B's conversations (expect 404)
- [ ] User in workspace A cannot approve workspace B's draft
- [ ] Expired and invalid tokens are rejected
- [ ] Agent cannot call admin-only endpoints

**Done when:** the isolation tests pass.

---

## Phase 4: Webhook and draft workflow (2-3 days)

- [ ] `POST /webhooks/messages/{workspace_key}`
- [ ] Verify an HMAC signature header using a per-workspace secret
- [ ] Reject invalid signatures with 401
- [ ] **Idempotency:** store the external message ID; the same ID sent twice must not create duplicates
- [ ] Save the incoming message, then generate the draft in a **background task** so the webhook responds fast
- [ ] If the LLM fails, save the draft as `failed` with an error note (the webhook still returns 200)
- [ ] `GET /drafts?status=pending`
- [ ] `POST /drafts/{id}/approve`, `POST /drafts/{id}/edit`, `POST /drafts/{id}/reject`
- [ ] On approve, call `sender.py` (mock send that logs and marks the draft `sent`)
- [ ] Block invalid transitions (e.g. rejecting an already sent draft returns 409)

**Tests:**

- [ ] Valid and invalid signature
- [ ] Duplicate webhook delivery
- [ ] LLM failure doesn't break the webhook
- [ ] Status transitions

**Done when:** you can send a fake webhook with `curl` and approve the resulting draft.

---

## Phase 5: Production polish (2 days)

- [ ] Dockerfile and a Docker Compose setup with app and Postgres
- [ ] Structured logging (never log API keys or full message bodies)
- [ ] Global exception handler with consistent error JSON
- [ ] Pagination on list endpoints
- [ ] Simple rate limit on the webhook endpoint
- [ ] GitHub Actions workflow: run `ruff` and `pytest`
- [ ] Test coverage on the critical paths (auth, isolation, providers)
- [ ] Add example requests in `README.md` (curl commands)

**README must include:**

- [ ] What the project does (2-3 sentences)
- [ ] Architecture diagram (a simple box diagram is fine)
- [ ] Database schema diagram
- [ ] How to run locally with each provider (Mock, Ollama, OpenAI, Claude)
- [ ] Environment variable table
- [ ] Deployment guide (Docker plus a free host like Render or Railway)
- [ ] How to run tests

**Done when:** a stranger can clone the repo and run it in under 10 minutes using the README.

---

## Phase 6: Stretch goals (pick any)

- [ ] Small React page to list and approve drafts
- [ ] Stripe-style usage limits per workspace (count LLM calls per month)
- [ ] Per-workspace provider settings (workspace A uses Claude, B uses Ollama)
- [ ] File attachments stored in S3 or MinIO
- [ ] Streaming replies via Server-Sent Events
- [ ] Conversation summaries using the LLM

---

## Skills you'll be able to claim after this

- FastAPI, Pydantic, dependency injection
- PostgreSQL, SQLAlchemy, Alembic migrations
- OpenAI and Claude API integration with error handling and retries
- Multi-tenant data isolation
- Webhooks with signature verification and idempotency
- Docker, CI, pytest, API documentation

## Notes to future you

- Keep commits small and write clear messages.
- Never commit `.env` files or API keys.
- When you adapt this to a real client job, the provider layer is the part to reuse first.
