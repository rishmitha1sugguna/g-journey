# Review Insights: an LLM pipeline and API for customer reviews

Classifies customer reviews by sentiment, topic and severity using an LLM, validates every answer before trusting it, and serves the classifier as a REST API.

> Sprout Eats is a fictional food-delivery company, used as a practice scenario.

## Why

A delivery company gets hundreds of reviews a week. Reading them by hand is slow, and the urgent ones (double charges, missing items) get lost among the rest. This project sorts every review automatically, so a team can see at a glance what is going wrong and where.

## How it works

1. **In:** `reviews.csv`, one review per row, with an ID and a city.
2. **Classify:** each review is sent to Claude (`claude-haiku-5-5`) with a system prompt asking for a JSON answer: sentiment, topic, severity and a one-line summary.
3. **Validate:** the model's reply is checked with a Pydantic model (`ReviewResult`). Sentiment, topic and severity must be one of a fixed set of values (`Literal`), so a made-up label or broken JSON is caught instead of silently saved.
4. **Out:** valid results go to `results.csv`, plus counts by topic, sentiment and city.

The same classifier is also served as an API with **FastAPI** (`api.py`):

| Endpoint | What it does |
| --- | --- |
| `GET /` | Health check |
| `POST /classify` | Send `{"review_text": "..."}`, get back the validated classification as JSON |

The API checks both sides. A request without `review_text` is rejected with **422** before the model is called (no cost). If the model's answer fails validation, the API returns **502** with a clear message instead of crashing.

## Example output

From a run on 24 sample reviews:

| review_id | sentiment | topic | severity | summary |
| --- | --- | --- | --- | --- |
| R003 | negative | missing_or_wrong_item | high | Customer paid for three items but received only two and awaits a refund. |
| R005 | neutral | pricing | low | Customer likes the food but says delivery fees have risen significantly. |
| R006 | negative | app_or_payment | high | App crashed at checkout and customer was charged twice. |

Summary counts: 15 negative, 5 positive, 4 neutral. Most common topic: `late_delivery` (6).

Example API call:

```bash
curl -X POST http://127.0.0.1:8000/classify \
  -H "Content-Type: application/json" \
  -d '{"review_text": "food was so cold"}'
```

```json
{"sentiment": "negative", "summary": "Customer says the food arrived very cold.", "severity": "low", "topic": "food_quality"}
```

## Run it

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install "fastapi[standard]" pytest
```

Create a `.env` file with your Anthropic API key:

```
ANTHROPIC_API_KEY=your-key-here
```

Then:

```bash
python review_insights.py      # run the pipeline on reviews.csv
fastapi dev api.py             # start the API, docs at http://127.0.0.1:8000/docs
pytest                         # run the tests
```

## Tests

`pytest` covers the counting logic and the Pydantic validation (valid answers accepted, invalid sentiment rejected), without making any API calls.

## Known issue: the model isn't always consistent

The same review can get a different label on different runs. For example, review R024 was classified as neutral on one run and negative on the next, and "food was cold" was rated medium severity once and low another time. LLMs are not fully deterministic, so a production system would need to measure this. A planned next step is a consistency check: classify each review several times and report how often the labels agree.

## Tech

Python, Anthropic API (Claude), Pydantic, FastAPI, pytest, Git and GitHub (feature branches and pull requests).

## Other files

`practice.py`, `first_ai.py` and `notes.txt` are early practice files from learning Python and the Anthropic API.
