# Harbour Ledger research desk

A research tool for the reporters of Harbour Ledger, a Bahraini daily newspaper. A reporter asks a
question, collects quotes from the newspaper's own archive as evidence, and gets an answer from an
AI model that cites those quotes. Signal & Noise builds it for the newspaper. This repo is an early
Flask app. When you join, it has a home page, an about page, the database setup with 24 demo
articles, and one empty module for each area of the app. You'll build the rest task by task. Read
`COMPANY.md` first: it has the requirements and the house rules.

## Your tasks
**Your exact task is in Darbni.** Open the task there and read its page: it has the paths, the
texts and the values (limits, names, keys) for YOUR version. Every intern gets their own version,
so a solution copied from someone else will fail the tests.

## Run it
```
python -m venv .venv
.venv\Scripts\activate          # Windows (on macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
flask --app desk run --debug
```
Open http://127.0.0.1:5000. The API answers JSON: try it with `curl`, or with the test client in
pytest. The database is `desk.sqlite`. Delete the file to start over.

## Test it
```
pytest
```
These tests are yours to run and extend. Darbni runs its own hidden tests on every submission,
each on a new, empty database: whatever your app needs (tables, rows) must be created by
`create_app`, from `desk/migrations/`.

## The database: migrations
`create_app` runs the `.sql` files in `desk/migrations/` in name order, and each file only ONCE
per database (the table `applied_migrations` remembers which ran). So:
- a new table, or a new column (`ALTER TABLE articles ADD COLUMN ...`), goes in a NEW file. Your
  task page names the file (for example `0004_questions.sql`): use that exact name, so the files
  of your tasks never clash, whatever order you do them in;
- a column you add to an existing table must allow NULL or have a DEFAULT;
- never edit a file that already ran: a database that has it never sees the change.

## Times
The database stores times in UTC, to the minute: `2026-11-23T21:40`. Bahrain is UTC+3, so that
story is on 24 November in Bahrain. Always get the time from `desk/clock.py`:
```python
from desk import clock

now = clock.now()                          # Bahrain time
stamp = clock.utc_stamp()                  # "2026-11-24T07:00": the way the database saves times
local = clock.from_utc(row["published_at"])  # a stored time, as Bahrain time
```
Templates can call `now()` too. Never `datetime.now()`: tests set the time with the app's `NOW`
setting (Bahrain time), like `tests/conftest.py` does (`"NOW": "2026-11-24T10:00"`).

## Embargoes
An article with an `embargo_until` later than now (both in UTC) is embargoed: the newspaper has it,
but nobody outside the desk may see it yet. Demo articles 23 and 24 are embargoed until
1 December 2026.

## The AI rule
All AI calls go through `desk/ai.py`. Always call it like this:
```python
from desk import ai

reply = ai.ask_llm(prompt)
```
Not `from desk.ai import ask_llm`: Darbni's tests swap `ai.ask_llm` for a fake model, and that
import would keep the real one. Darbni also checks the code for that import in AI tasks. `ask_llm`
can fail, and it can answer something you did not ask for, so always have a fallback.

Darbni's fake model keeps the first 8,000 characters of each prompt. Keep your prompts well under
that: a task that checks what must NOT be in a prompt fails a prompt of 8,000 characters or more,
because the rest could not be checked.

No model is connected on your machine: `ask_llm` raises `RuntimeError`, like a model that is down.
To try your feature, swap in a fake reply in a test:
```python
def test_answer(client, monkeypatch):
    from desk import ai

    prompts = []
    monkeypatch.setattr(ai, "ask_llm", lambda prompt: prompts.append(prompt) or "fake reply [S1]")
    ...
```

## Where things are
Each area of the app has its own module with a blueprint `bp`, already registered in
`create_app`. Add a route to the module of its area.

| File | What it does |
|---|---|
| `desk/__init__.py` | `create_app(settings)`: builds the app and runs the migrations |
| `desk/config.py` | the default settings |
| `desk/pages.py` | the HTML pages: home `/` and about `/about` |
| `desk/articles.py` | the articles as JSON |
| `desk/search.py` | search in the articles |
| `desk/questions.py` | reporters' questions |
| `desk/evidence.py` | quotes from articles that back up an answer |
| `desk/answers.py` | the AI answer to a question |
| `desk/stats.py` | the desk's numbers |
| `desk/corrections.py` | corrections to articles (staff only) |
| `desk/audit.py` | a record of every answer attempt (staff only) |
| `desk/desks.py` | the newsroom's desks |
| `desk/debug.py` | `/debug/config`: the settings, to check a deploy |
| `desk/clock.py` | `clock.now()`, `clock.utc_stamp()`, `clock.from_utc()`: the only way to read the time |
| `desk/db.py` | `db.connect()` and the migrations |
| `desk/migrations/` | the `.sql` files, each run once, in name order |
| `desk/ai.py` | `ask_llm(prompt)`, the only way to call AI |
| `desk/templates/` | `base.html` (header, footer) and one template per page |
| `desk/static/style.css` | the styles |
| `tests/` | pytest tests |
