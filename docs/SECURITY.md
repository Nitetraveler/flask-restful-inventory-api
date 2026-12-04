# Container Security Assessment

Author: Tariq Hussain

## Verified controls

| Control | Result |
|---|---|
| Non-root UID 1000 | PASS |
| Multi-stage build | PASS |
| Read-only root filesystem | PASS |
| All capabilities dropped | PASS |
| No new privileges | PASS |
| Restricted tmpfs | PASS |
| Persistent volume | PASS |
| Database health check | PASS |
| SQLite write operations | PASS |
| Inventory preservation | PASS |

## Filesystem boundaries

Application root filesystem: read-only.
Temporary filesystem: 64 MB, noexec and nosuid.
Database volume: writable at /app/instance.

## Image comparison

Baseline: 220637244 bytes.
Hardened: 220637929 bytes.
Increase: 685 bytes.

## Residual risks

Authentication, authorization, TLS, formal vulnerability
assessment and penetration testing are outside this lab.

The development secret fallback is not suitable for production.
Privileged Docker operators can inspect environment variables.
Dependencies require review before real deployment.

This is an educational security assessment, not a certification.

![Security](../portfolio/security/23-runtime-hardening.png)
