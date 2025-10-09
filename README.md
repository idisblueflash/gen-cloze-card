# gen-cloze-card

## Echo API

Run the lightweight API server:

```bash
python server.py --port 8000
```

Send a POST request with JSON containing a `text` field (example uses `curl`):

```bash
curl -X POST http://localhost:8000/echo \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello"}'
```

The server responds with the same payload:

```json
{"text": "Hello"}
```
