# Stock Data API

A Flask web application that queries end-of-day stock market data from the [MarketStack API](https://marketstack.com/) and displays results in a multi-tab OHLCV table — one tab per ticker symbol.

---

## Features

- Query one or more ticker symbols in a single request (e.g. `AAPL, MSFT, TSLA`)
- Filter by date range, sort order, result limit, and offset
- Results grouped by symbol with a tab per ticker
- OHLCV table: Open, High, Low, Close, Volume
- CSRF-protected form via Flask-WTF
- Responsive layout with a mobile hamburger menu

---

## Project Structure

```
.
├── app.py               # Flask app, form definition, API fetch logic
├── templates/
│   └── index.html       # Jinja2 template — form + tabbed results
├── static/
│   └── style.css        # Custom styles (warm parchment palette, navy/gold accents)
├── requirements.txt
└── .env                 # Secrets — never committed (see Setup)
```

---

## Setup

### 1. Clone and create a virtual environment

```bash
git clone <repo-url>
cd "Request Response API app"
python -m venv .venv
.venv\Scripts\activate       # Windows
# source .venv/bin/activate  # macOS / Linux
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
SECRET_KEY=<your-flask-secret-key>
API_KEY=<your-marketstack-api-key>
URL=https://api.marketstack.com/v1/eod
```

- Get a free API key at [marketstack.com](https://marketstack.com/)
- Generate a `SECRET_KEY` with `python -c "import secrets; print(secrets.token_hex(32))"`

### 4. Run the app

```bash
python app.py
```

Open [http://localhost:5000](http://localhost:5000) in your browser.

---

## Usage

| Field | Description |
|---|---|
| **Symbols** | Comma-separated tickers, e.g. `AAPL, MSFT` (required) |
| **Sort** | `Ascending` or `Descending` by date |
| **Date From / To** | Optional date range filter (`YYYY-MM-DD`) |
| **Limit** | Max records to return (API default: 100) |
| **Offset** | Records to skip — use with Limit for pagination |

Submit the form to fetch data. Each symbol gets its own tab with a sortable OHLCV table.

---

## Dependencies

| Package | Purpose |
|---|---|
| Flask | Web framework |
| Flask-Bootstrap5 | Bootstrap 5 integration |
| Flask-WTF | CSRF protection + WTForms integration |
| WTForms | Form definition and validation |
| requests | HTTP client for MarketStack API |
| python-dotenv | `.env` file loading |

---

## API Reference

This app consumes the **MarketStack End-of-Day Data** endpoint:

```
GET https://api.marketstack.com/v1/eod
```

Key parameters used: `symbols`, `sort`, `date_from`, `date_to`, `limit`, `offset`, `access_key`.

Full documentation: [marketstack.com/documentation](https://marketstack.com/documentation)
