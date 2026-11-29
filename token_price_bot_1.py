#!/usr/bin/env python3
"""token-price-bot-1 — Telegram bot that reports token prices"""

import configparser
import json
import sys
from pathlib import Path

CONFIG_PATH = Path(__file__).parent / "config" / "local.ini"


def load_config() -> configparser.ConfigParser:
    cfg = configparser.ConfigParser()
    if not CONFIG_PATH.exists():
        print(f"config not found: {CONFIG_PATH}")
        print("copy config/local.example.ini and edit it")
        sys.exit(1)
    cfg.read(CONFIG_PATH, encoding="utf-8")
    return cfg


def main():
    cfg = load_config()
    section = cfg["wallet"] if "wallet" in cfg else None

    print("token-price-bot-1")
    print("=" * 40)
    if section:
        name = section.get("name", "main")
        net = section.get("network", "ethereum")
        deriv = section.get("derivation", "m/44'/60'/0'/0/0")
        status = section.get("status", "unknown")
        print(f"  wallet:   {name}")
        print(f"  network:  {net}")
        print(f"  deriv:    {deriv}")
        print(f"  status:   {status}")
        bal = section.get("balance_last_known", "0")
        print(f"  balance:  {bal}")
    print()
    print("done.")


if __name__ == "__main__":
    main()
