# Chile Legal AI

Prototype legal research assistant focused on Chilean employment law. Includes fictional-text retrieval and a non-live PJUD official-portal navigation scaffold; an authorized live PJUD data integration has not yet been established.

## Status
Work in progress — API prototype and safe PJUD consultation navigation implemented; no live PJUD access.

## Structure
- `data/`
- `notebooks/`
- `src/`
- `tests/`
- `evaluation/`
- `app/`

## Setup
Proposed Python dependencies are listed in requirements.txt; versions and execution instructions remain to be validated.

## Responsible use
Use only authorized data and code. Do not commit confidential information or credentials.


## Runnable starter example

[examples/retrieval.py](examples/retrieval.py) — Lexical retrieval baseline using fictional text; no legal advice or LLM generation.

```sh
python examples/retrieval.py
```

This is newly authored demonstration code, not recovered original coursework, thesis code, or production code. Execution has not yet been independently verified. Requires Python and scikit-learn; install with `pip install scikit-learn numpy`.


## API prototype

POST /search with question and optional k. Fictional corpus, lexical retrieval only; no LLM or authoritative legal sources yet.

```bash
pip install -r requirements-api.txt
python -m uvicorn api.main:app --reload
# Open http://127.0.0.1:8000/docs
python -m pytest tests
# Optional container:
docker build -t portfolio-api .
docker run --rm -p 127.0.0.1:8000:8000 portfolio-api
```

Prototype only. Tests and container build have not yet been executed. Do not expose publicly without security review.

## PJUD case consultation integration (scaffold)

The repository now offers safe navigation endpoints for **official Chilean Judiciary portals**. These routes **do not retrieve live case data** or rely on undocumented PJUD services.

- `GET /cases/lookup?rit=T-123-2026&court=Tribunal%20Laboral` — validates the RIT format and returns the official case consultation portal; does **not** confirm that a case exists.
- `GET /cases/jurisprudence` — returns the official jurisprudence search entry point.
- Technical access and privacy plan: [docs/PJUD_INTEGRATION.md](docs/PJUD_INTEGRATION.md).
- Tests: [tests/test_pjud.py](tests/test_pjud.py).

```bash
pip install -r requirements-api.txt
python -m uvicorn api.main:app --reload
python -m pytest tests
```

**Next milestone:** choose an officially supported or contractually authorized read-only data provider, then implement verified case queries and document ingestion with source traceability. Do not commit real case files, private client information or credentials.
