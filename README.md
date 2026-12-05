# cli-totp

A lightweight TOTP authenticator that runs straight from the terminal. No external libraries, no bloated desktop apps, just pure Python.

Built this because opening an app just to grab a 6-digit code every time gets annoying fast.

## Features
- Zero dependencies (uses only built-in Python modules)
- Saves secret keys locally in `totp.json`
- Clean terminal output with a live, single-line countdown timer
- Exits automatically once the code expires

## Usage

**1. Save a new account:**
```bash
python totp.py new Google JBSWY3DPEHPK3PXP
```

**2. Get a specific TOTP code:**
```bash
python totp.py Google
```

**3. View all saved TOTPs:**
```bash
python totp.py all
```

## Example Output
```text
--------------------------------
Google
482910
--------------------------------
Time left: 24s
```

## Note
Your keys are stored locally in `totp.json` in the same folder as the script. Keep that file private.
