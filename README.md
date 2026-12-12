# Notifications Service

Accepts and lists demo business events.

## Run
```bash
pip install -r requirements.txt
uvicorn app:app --port 8005
```

Called by `qodo-test-payments` after a successful payment. Events are stored in memory.

See [CONTRACT.md](CONTRACT.md).
