# Pigeon Fact of the Day

A tiny local Flask app that shows one daily multiple-choice pigeon quiz and one pigeon photo.

## Run Locally

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/flask --app app run --host 127.0.0.1 --port 5002
```

Open `http://127.0.0.1:5002`.

## Test

```bash
.venv/bin/python -m pytest
```
