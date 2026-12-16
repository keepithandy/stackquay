# SQ-AUDIT V2 — Infrastructure hardening

Baseline: 3c0e95a7315b5e7acca8d38d2de60b6b3b4024a5. Owner approved SQ-AUDIT V2; merge and release are separate gates.

## Initial implementation

- SQ-A01: revoke restored database-backed sessions and API tokens before traffic resumes. Old password hashes, account status and stateless signed links remain recovery risks; review accounts and rotate secrets as appropriate.
- SQ-A02: send registration email after the account creation transaction; return generic acceptance on transport errors so resend remains possible.
- SQ-A04: sanitize transport failure logs; durable asynchronous delivery and retries remain planned.
- SQ-A08: log basic login/logout outcomes without credentials; structured security event history remains planned.
- SQ-A03: account-aware distributed throttling requires a dedicated abuse-resistance design (avoid attacker-triggered account lockouts).
- SQ-A05: resolve and verify multi-platform container image digests before pinning.
- SQ-A06: design rollback with migration compatibility and backup checks; no unsafe automatic restore.
- SQ-A07: design readiness access and overload protection without breaking existing health probes.

## Verification

Added recovery and email outage regressions and extended the production restore drill. Local execution NOT RUN; GitHub CI required. No API/schema or migration changes. No release or merge authorized.
