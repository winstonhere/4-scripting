# 4-scripting

This repository contains two programs that accept a name as a command-line
argument and print a greeting with the current date and time in the
**Asia/Kolkata (IST)** timezone.

## Files

- `hello.sh` — Bash implementation.
- `hello.py` — Python implementation.

## Bash script (`hello.sh`)

**Bash is an interpreted language**, not a compiled language. The Bash
interpreter reads and executes the script.

### Run

Open a terminal in the repository directory and run:

```bash
chmod +x hello.sh
./hello.sh Winston
```

You can also run it without making it executable:

```bash
bash hello.sh Winston
```

The script uses `TZ="Asia/Kolkata"` with the `date` command, so the displayed
time is in India Standard Time regardless of the computer's configured
timezone.

## Python script (`hello.py`)

**Python is generally an interpreted language**, not a traditionally compiled
language. The Python interpreter executes the source code (although Python
may create bytecode internally).

### Run

Python 3.9 or newer is recommended because the script uses the built-in
`zoneinfo` module.

```bash
python3 hello.py Winston
```

The script uses `datetime.now(ZoneInfo("Asia/Kolkata"))` to obtain a
timezone-aware date and time in India Standard Time.

## Example output

The exact date and time will depend on when you run the program.

```text
Hello Winston, right now the time is 2026-12-18 09:25:00 IST
```

## Requirements

- Bash (available by default on most Linux distributions, including Kali Linux).
- Python 3.9 or newer.

## Notes

Both scripts require exactly one name argument. If the argument is missing,
they display usage information.
