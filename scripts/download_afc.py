"""Download known public judgment URLs locally; no authentication bypass."""
import json
from pathlib import Path
from urllib.request import urlopen, Request
import hashlib
import pymupdf

def main():
    manifest = Path(__file__).resolve().parents[1] / "data" / "afc_pdf_sources.json"
    out = Path.home() / "chile-legal-ai-corpus"
    out.mkdir(exist_ok=True)
    for entry in json.loads(manifest.read_text(encoding="utf-8")):
        if not entry["status"].startswith("primary_text_verified"):
            print(entry["rol"], "manual verification required")
            continue
        try:
            with urlopen(Request(entry["source_url"], headers={"User-Agent":"ChileLegalAI research pilot"}), timeout=30) as response:
                raw = response.read(25_000_001)
            if len(raw)>25_000_000 or not raw.startswith(b"%PDF-"):
                raise ValueError("Invalid or oversized PDF")
            with pymupdf.open(stream=raw, filetype="pdf") as doc:
                if not len(doc): raise ValueError("Empty PDF")
            stem = out / entry["rol"]
            stem.with_suffix(".pdf").write_bytes(raw)
            stem.with_suffix(".json").write_text(json.dumps({**entry,"sha256":hashlib.sha256(raw).hexdigest(),"review_required":True},ensure_ascii=False,indent=2),encoding="utf-8")
            print(entry["rol"], "downloaded locally; review before publication")
        except Exception as exc:
            print(entry["rol"], "FAILED:", exc)

if __name__ == "__main__":
    main()
