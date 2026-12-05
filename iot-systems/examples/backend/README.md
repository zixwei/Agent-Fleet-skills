# Telemetry ingestion example

Minimal backend for `iot-systems/references/fleet-ota-and-backend.md`: devices publish over MQTT with TLS and per-device certificates; a bridge passes each message to `accept()`, which stores it exactly once, keyed by `(device_id, msg_id)`. A teaching example, not a product.

| Task | Command |
|---|---|
| Tests (SQLite) | `pip install fastapi httpx pytest`, then `python3 -m pytest -q` |
| HTTP service, SQLite | `INGEST_TOKEN=change-me uvicorn app:app` |
| PostgreSQL + TimescaleDB | `psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -f schema.sql`, then run with `DATABASE_URL=postgresql://...` |
| MQTT bridge | `MQTT_CA=ca.pem MQTT_CERT=ingest.pem MQTT_KEY=ingest.key python app.py mqtt broker.example.com` |

What the code shows:
- The device assigns `msg_id` and keeps it unique across reboots. MQTT packet identifiers cannot de-duplicate: they are per hop and reused.
- The device id comes from the topic or URL, which the broker ACL ties to the client certificate, never from the payload.
- Timestamps need a time zone, must be after 2024 and at most 5 minutes ahead; old readings from a backlog are accepted.
- A duplicate is acknowledged (`"duplicate"`) so the device stops resending it.
- The bridge sends the PUBACK after `accept()` returns. If `accept()` raises, the bridge stops before the PUBACK; whether the broker resends depends on the session (clean start off, session expiry above 0) and on the broker's shared-subscription handling. Run it under a supervisor.

Before production: JWT auth for user endpoints, a connection pool (`psycopg_pool`), Redis for latest state and rate limits, a job that prunes `ingest_seen`, Grafana on `telemetry_1h`.

Checked October 2026: tests on SQLite; the portable schema and the app against PostgreSQL 16 (psycopg 3.3.6); a uvicorn smoke test. The TimescaleDB section was not run here.
