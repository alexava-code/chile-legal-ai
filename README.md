# Chile Legal AI

Planned source-grounded legal research assistant focused on Chilean employment law. No retrieval pipeline implemented yet.

## Status
Work in progress — initial repository scaffold.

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
