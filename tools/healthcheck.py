#!/usr/bin/env python3
"""Health check with retries. Exits 0 if the URL answers 200, otherwise 1.

Example:
    python tools/healthcheck.py http://localhost:8080/health --retries 3 --delay 5 --json
"""
import argparse
import json
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime


def fetch_status(url, timeout):
    """Return the HTTP status code, or 0 when nothing answered (like curl's 000)."""
    try:
        with urllib.request.urlopen(url, timeout=timeout) as response:
            return response.status
    except urllib.error.HTTPError as error:
        return error.code
    except (urllib.error.URLError, TimeoutError, OSError):
        return 0


def check(url, retries=3, delay=5.0, timeout=10.0, fetch=None, sleep=time.sleep):
    """Try up to `retries` times; no sleep after the last attempt."""
    fetch = fetch or fetch_status
    attempts = []
    for number in range(1, retries + 1):
        code = fetch(url, timeout)
        attempts.append(
            {
                "attempt": number,
                "code": code,
                "time": datetime.now().isoformat(timespec="seconds"),
            }
        )
        if code == 200:
            return {"url": url, "ok": True, "attempts": attempts}
        if number < retries:
            sleep(delay)
    return {"url": url, "ok": False, "attempts": attempts}


def main(argv=None):
    parser = argparse.ArgumentParser(description="HTTP health check with retries")
    parser.add_argument("url")
    parser.add_argument("--retries", type=int, default=3)
    parser.add_argument("--delay", type=float, default=5.0)
    parser.add_argument("--timeout", type=float, default=10.0)
    parser.add_argument("--json", action="store_true", help="print the result as JSON")
    parser.add_argument("--log", help="append one line per attempt to this file")
    args = parser.parse_args(argv)

    result = check(args.url, args.retries, args.delay, args.timeout)

    if args.log:
        with open(args.log, "a", encoding="utf-8") as handle:
            for item in result["attempts"]:
                handle.write(f"{item['time']} attempt={item['attempt']} url={args.url} code={item['code']}\n")

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("PASS" if result["ok"] else "FAIL")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
