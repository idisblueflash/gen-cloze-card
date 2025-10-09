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

Chunk input text into individual cards:

```bash
curl -X POST http://localhost:8000/chunk \
  -H "Content-Type: application/json" \
  -d '{"text": "First card\nSecond card"}'
```

Response:

```json
{"chunks": ["First card", "Second card"]}
```
