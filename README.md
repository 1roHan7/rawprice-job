# rawprice-job

Reads a daily price file (CSV), loads it with pandas and logs how many rows were loaded. It's the first step of a market data ingestor: later versions will validate prices and write them to Postgres.

## Setup

Needs Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
git clone <your-repo-url>
cd rawprice-job
uv sync
```

## Config

Settings come from the command line or environment variables. Priority: command line > environment variable > default. A required setting with no value stops the job with a clear error.

| Variable | Required | Example | Meaning |
|---|---|---|---|
| `RAWPRICE_INPUT_PATH` | Yes, unless a path is passed on the command line | `data/prices.csv` | The price file to load |
| `RAWPRICE_LOG_LEVEL` | No (default `INFO`) | `DEBUG` | How much the job logs |

Copy `.env.example` to `.env` and fill in real values. `.env` is ignored by Git and never committed.

## Run

```bash
# Path on the command line
uv run rawprice-job data/prices.csv

# Or from the environment variable
export RAWPRICE_INPUT_PATH=data/prices.csv
uv run rawprice-job
```

## Test

```bash
uv run pytest -v
```
