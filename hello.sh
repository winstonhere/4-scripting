#!/usr/bin/env bash

# Always display the current date and time in India Standard Time.
if [[ $# -ne 1 ]]; then
    echo "Usage: $0 <name>"
    exit 1
fi

name="$1"
current_time=$(TZ="Asia/Kolkata" date '+%Y-%m-%d %H:%M:%S %Z')

echo "Hello ${name}, right now the time is ${current_time}"
