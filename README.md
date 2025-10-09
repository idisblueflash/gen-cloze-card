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

Convert the word before a hint (parentheses) into an Anki cloze deletion:

```bash
curl -X POST http://localhost:8000/convert-before-hint \
  -H "Content-Type: application/json" \
  -d '{"text": "Q: Where do new items enter in a queue?\nA: At the rear (concept)."}'
```

Response:

```json
{"text": "Q: Where do new items enter in a queue?\nA: At the {{c1::rear}} (concept)."}
```

Multiple hints are numbered incrementally:

```bash
curl -X POST http://localhost:8000/convert-before-hint \
  -H "Content-Type: application/json" \
  -d '{"text": "Q: What is a queue?\nA: New items go to the rear (concept) while old ones leave the front(concept)."}'
```

```json
{"text": "Q: What is a queue?\nA: New items go to the {{c1::rear}} (concept) while old ones leave the {{c2::front}} (concept)."}
```

Convert markdown bold markers into HTML `<b>` tags:

```bash
curl -X POST http://localhost:8000/convert-bold \
  -H "Content-Type: application/json" \
  -d '{"text": "Q: What **rule** does a **queue** follow?"}'
```

```json
{"text": "Q: What <b>rule</b> does a <b>queue</b> follow?"}
```

Create cloze-deletion cards from a plain text file and download them in one step:

```bash
curl -X POST http://localhost:8000/cloze-deletion \
  -H "Content-Type: application/json" \
  --data "$(jq -Rs '{text: .}' cards.txt)" \
  -o cloze-deletion.csv
```

`cards.txt` can contain your multiline content exactly as you want it. The command uses `jq -Rs` to wrap the file in the correct JSON payload.

If you prefer a shortcut, `./upload.sh cards.txt` will do the same (defaults to `cards.txt` when no argument is supplied). The script relies on `jq`; install it first (`brew install jq`, `apt-get install jq`, etc.).

Download cards as a CSV file:

```bash
curl -X POST http://localhost:8000/export \
  -H "Content-Type: application/json" \
  -d '{"text": "SuperMemo helps you remember by using {{c1::spaced repetition}}.\nThe capital of France is {{c1::Paris}}.\nWater boils at {{c1::100°C}} under {{c2::standard pressure}}."}' \
  -o cards.csv
```

The generated CSV contains each non-empty line quoted on its own row.

## Development

Run with auto-reload so server restarts when Python files change:

```bash
python server.py --watch
```

## Environment

Set up a local virtual environment so the project runs with an isolated Python interpreter (the code only needs the standard library right now, so no extra installs are required):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

## Tests

Run the test suite with `pytest`:

```bash
pytest
```
