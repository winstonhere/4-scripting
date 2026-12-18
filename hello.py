#!/usr/bin/env python3

import argparse
from datetime import datetime
from zoneinfo import ZoneInfo

def main():
    parser = argparse.ArgumentParser(
        description="Print a greeting with the current India date and time."
    )
    parser.add_argument("name", help="Name to include in the greeting")
    args = parser.parse_args()

    current_time = datetime.now(ZoneInfo("Asia/Kolkata"))
    formatted_time = current_time.strftime("%Y-%m-%d %H:%M:%S %Z")

    print(f"Hello {args.name}, right now the time is {formatted_time}")

if __name__ == "__main__":
    main()
