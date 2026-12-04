# Troubleshooting and Recovery

Author: Tariq Hussain

## Drill A: Port conflict

A Gunicorn listener occupied port 8000.
Docker could not publish the same host port.

Diagnosis:

    sudo ss -ltnp | grep ':8000 '

Recovery involved identifying the Gunicorn master,
terminating it gracefully and removing the failed container.

## Drill B: SQLite permissions

A temporary database directory was not writable
by the non-root runtime user.

Correcting ownership to the lab UID and GID restored
database connectivity.

## Drill C: Health-check failure

A deliberately incorrect health URL caused an unhealthy
container state.

Diagnosis:

    docker inspect --format '{{json .State.Health}}' inventory

The temporary broken image and container were removed.
The correct health endpoint was preserved.

## Operational lessons

- Wait for PID-file creation.
- Verify process identity before sending signals.
- Use bounded readiness checks.
- Avoid early-exiting grep pipelines with pipefail.
- Verify database integrity after troubleshooting.

All three controlled troubleshooting drills passed.

![Troubleshooting](../portfolio/security/26-troubleshooting-drills.png)
