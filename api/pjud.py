"""Safe PJUD integration scaffold.

This module intentionally does NOT scrape the PJUD website or call
undocumented endpoints. It returns an official lookup entry point until
an authorized, documented provider is configured.
"""
import re
from fastapi import APIRouter, HTTPException, Query

router = APIRouter(prefix="/cases", tags=["Judicial cases"])
OFFICIAL_CASE_PORTAL = "https://oficinajudicialvirtual.pjud.cl/home/index.php"
OFFICIAL_JURISPRUDENCE_PORTAL = "https://www.pjud.cl/portal-unificado-sentencias"
RIT_PATTERN = re.compile(r"^[A-Z]{1,4}-[0-9]{1,8}-[0-9]{4}$")


@router.get("/lookup")
def case_lookup(
    rit: str = Query(description="RIT such as T-123-2026"),
    court: str | None = Query(default=None, max_length=120),
):
    """Validate a case identifier and provide the official manual lookup portal."""
    normalized = rit.strip().upper()
    if not RIT_PATTERN.fullmatch(normalized):
        raise HTTPException(
            status_code=422,
            detail="Invalid RIT. Expected format such as T-123-2026.",
        )
    return {
        "rit": normalized,
        "court": court,
        "official_portal": OFFICIAL_CASE_PORTAL,
        "status": "manual_lookup_required",
        "live_pjud_lookup": False,
        "instructions": (
            "Open the official portal, select Consulta Causas and enter the "
            "RIT, the relevant court and any other fields requested."
        ),
        "notice": "No direct PJUD API access is configured or claimed.",
    }


@router.get("/jurisprudence")
def jurisprudence_portal():
    """Return the official sentencing/jurisprudence search entry point."""
    return {
        "official_portal": OFFICIAL_JURISPRUDENCE_PORTAL,
        "live_pjud_lookup": False,
        "instructions": "Use the official jurisprudence search filters.",
    }
