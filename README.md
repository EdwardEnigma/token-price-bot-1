# token-price-bot-1

Telegram bot that reports token prices.

## Features

- Reads wallet configuration from a local INI file
- Supports multiple networks
- Prints wallet status and last known balance
- Minimal dependencies

## Installation

```bash
git clone https://github.com/node-runner/token-price-bot-1.git
cd token-price-bot-1
python -m venv .venv
.venv/bin/activate        # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
```

## Configuration

Copy the example config and fill in your values:

```bash
cp config/local.example.ini config/local.ini
```

Then edit `config/local.ini`.

> **Note:** `config/local.ini` is listed in `.gitignore` but I keep
> a copy in the repo for reference while switching machines.

## Usage

```bash
python token_price_bot_1.py
```

## Project structure

```
token-price-bot-1/
├── token_price_bot_1.py
├── config/
│   ├── local.example.ini
│   └── local.ini
├── requirements.txt
├── CHANGELOG.md
└── README.md
```

## License

MIT
