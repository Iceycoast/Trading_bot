# Binance Futures Testnet Trading Bot

A Python CLI application that places **MARKET** and **LIMIT** orders on Binance USDT-M Futures Testnet using signed REST API requests.

---

## 1. Project Overview

This application sends authenticated order requests to the Binance Futures Testnet API. It uses HMAC SHA256 request signing and timestamp-based authentication. All orders are executed against the Binance Futures Testnet environment; no real funds are used.

---

## Architecture Overview

The application follows a layered design:

- **CLI Layer (`cli.py`)** – Handles user input, prints output, and orchestrates execution.
- **Business Layer (`orders.py`)** – Validates input and executes order logic.
- **API Layer (`client.py`)** – Handles request signing, authentication headers, and HTTP communication.
- **Validation Layer (`validators.py`)** – Performs defensive input validation before API calls.
- **Infrastructure (`logging_config.py`, `config.py`)** – Handles logging setup and environment configuration.

This separation keeps concerns isolated and makes the code modular and easier to extend.

---

## 2. Features

- **Order types:** MARKET and LIMIT (GTC)
- **Sides:** BUY and SELL
- **Authentication:** HMAC SHA256 request signing with timestamp and X-MBX-APIKEY authentication header
- **Validation:** Input validation (symbol, side, type, quantity, price for LIMIT) before the API call
- **Logging:** Structured logging of requests, responses, and errors to file and console
- **Error handling:** Exceptions from the API or network are caught and reported; exit code 1 on failure, 0 on success

---

## 3. Project Structure

```
Trading_bot/
├── cli.py                 # CLI entry point (argparse)
├── requirements.txt
├── logs/
│   └── trading.log        # Created at runtime
└── bot/
      ├── __init__.py
      ├── client.py          # Binance Futures API client (signing, headers, HTTP)
      ├── config.py         # Environment variable loading
      ├── logging_config.py # Logging setup
      ├── orders.py         # Order execution (calls validators + client)
      └── validators.py     # Input validation
```

---

## 4. Setup Instructions

**Requirements:** Python 3.10+, `requests`, `python-dotenv`

1.  **Clone or copy the project** and go to the project directory.

2.  **Create a virtual environment (recommended):**

    ```bash
    python3 -m venv venv
    source venv/bin/activate   # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Create a `.env` file** in the project root with your Binance Testnet API credentials (see below). Do not commit this file.

---

## 5. .env Example

Create a file named `.env` in the project root:

```env
BINANCE_API_KEY=your_testnet_api_key
BINANCE_SECRET_KEY=your_testnet_secret_key
BASE_URL=https://testnet.binancefuture.com
```

- `BINANCE_API_KEY` and `BINANCE_SECRET_KEY` are **required**. Create keys at [Binance Futures Testnet](https://testnet.binancefuture.com).
- `BASE_URL` is optional; it defaults to `https://testnet.binancefuture.com` if omitted.

---

## 6. How to Run a MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002
```

- `--symbol`: Trading pair (e.g. `BTCUSDT`). Must be uppercase.
- `--side`: `BUY` or `SELL`
- `--type`: `MARKET`
- `--quantity`: Order size (e.g. `0.002`)

---

## 7. How to Run a LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 66000
```

- `--price` is **required** for LIMIT orders. The order is sent with `timeInForce=GTC`.

---

## 8. Example CLI Output

**Success (MARKET):**

```
-----------------------------
Order Summary
-----------------------------
Symbol   : BTCUSDT
Side     : BUY
Type     : MARKET
Quantity : 0.002
-----------------------------

Order Placed Successfully!
Order ID       : 12587520428
Status         : NEW
Executed Qty   : 0.000
Average Price  : 0.00
```

**Failure:**

```
-----------------------------
Order Summary
...
-----------------------------

Order Failed!
Reason: Binance API Error -4164: Order's notional must be no smaller than 100 (unless you choose reduce only).
```

(Exit code: 1)

---

## 9. Logging

Logging is configured in `bot/logging_config.py` and is initialized when the CLI runs.

- **File:** `logs/trading.log` (directory is created if missing)
- **Console:** Same log messages are also printed to stdout.
- **Format:** `%(asctime)s | %(levelname)s | %(message)s`
- **Contents:** INFO for each request (endpoint and payload) and API response; ERROR for API or network failures.

Example lines in `logs/trading.log`:

```
2026-03-03 04:39:33,204 | INFO | POST /fapi/v1/order | Payload={...}
2026-03-03 04:39:33,638 | INFO | Response | {...}
2026-03-03 04:39:33,639 | ERROR | API Error: Binance API Error -4164: ...
```

---

## 10. Assumptions and Notes

- **Testnet only.** The default base URL is the Binance Futures Testnet. Do not use production keys in `.env`.
- **Symbol format.** Symbols must be uppercase (e.g. `BTCUSDT`). Validation enforces this.
- **Binance rules.** Order size, notional, and price rules (e.g. minimum notional) are enforced by the exchange; the bot only sends the request and surfaces API errors.
- **Exit codes.** The process exits with 0 on success and 1 when an exception occurs (validation, API error, or network error).
- **LIMIT orders.** Sent with `timeInForce=GTC`. No other TIF options are implemented.

---

## 11. Security Notes

- **Do not commit `.env`.** It contains your API key and secret. Add `.env` to `.gitignore` and keep it only on your machine.
- Use **Testnet API keys** only. Restrict key permissions on the exchange if possible.
- Keep `BINANCE_SECRET_KEY` confidential; it is used to sign requests and must never be shared or logged.
