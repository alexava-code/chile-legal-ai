# Chilean Judiciary (PJUD) integration plan

## Status (December 2026)
- Verified official public entry points:
  - Case consultation: https://oficinajudicialvirtual.pjud.cl/home/index.php
  - Jurisprudence: https://www.pjud.cl/portal-unificado-sentencias
- No official, documented machine-to-machine case search API has been verified.
- **The current application does not access or search live PJUD records.**
- `GET /cases/lookup?rit=T-123-2026` validates RIT syntax and returns the official manual lookup entry point.
- `GET /cases/jurisprudence` returns the official jurisprudence portal.

## Target architecture (not yet implemented)
1. Establish a permitted, documented data access method with PJUD or an authorized provider.
2. Implement a provider adapter with explicit authentication and strict read-only operations.
3. Obtain public, authorized judicial records; preserve court, RIT/RUC/ROL, dates, document identifiers and source URLs.
4. Normalize metadata, redact or avoid unnecessary personal data, and securely store only authorized content.
5. Index allowed judgments with hybrid lexical + embedding retrieval.
6. Use retrieval-augmented generation with pinpoint citations, confidence signals and human review.
7. For monitoring, implement a consented scheduled job with rate limits and audit logs.

## Safety and access rules
- Never bypass CAPTCHA, access controls, ClaveÚnica authentication, or technical restrictions.
- Never submit credentials, case files, or private litigant details to a public GitHub repository.
- Respect reserved causes, data minimization and document licensing/terms.
- Fail explicitly for authorization errors, missing results, or blocked requests.
- Do not assert that a RIT exists from syntactic validity alone.

## Future authorized provider contract (design only)
Input: jurisdiction, court, RIT/RUC/ROL, optional date filters.
Output: case metadata, dated public movements, official source URL, retrieval timestamp and access/provenance status.
```
GET /cases/{case_id}          # future, requires authorized provider
GET /cases/{case_id}/events   # future, requires authorized provider
POST /jurisprudence/search    # future, requires authorized provider
```

## Sources
- PJUD public case portal: https://oficinajudicialvirtual.pjud.cl/home/index.php
- PJUD sentencing portal: https://www.pjud.cl/portal-unificado-sentencias
- ChileAtiende case guidance: https://www.chileatiende.gob.cl/fichas/10087
