import base64
import hashlib
import hmac
import json
import os
import struct
import sys
import time

# Saves totp.json in the exact same folder as totp.py
DB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "totp.json")
LINE = "-" * 32


def load_secrets():
    if not os.path.exists(DB_FILE):
        return {}
    with open(DB_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def generate_totp(secret):
    secret = secret.replace(" ", "").upper()
    secret += "=" * ((8 - len(secret) % 8) % 8)
    key = base64.b32decode(secret, casefold=True)
    counter = int(time.time() // 30)
    msg = struct.pack(">Q", counter)
    digest = hmac.new(key, msg, hashlib.sha1).digest()
    offset = digest[-1] & 0x0F
    raw = struct.unpack(">I", digest[offset : offset + 4])[0]
    code = (raw & 0x7FFFFFFF) % 1000000
    return f"{code:06d}"


def save_secret(title, secret):
    generate_totp(secret)
    secrets = load_secrets()
    secrets[title] = secret.replace(" ", "").upper()
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(secrets, f, indent=4)
    print(LINE)
    print(f"Saved '{title}' to totp.json.")
    print(LINE)


def show_totp_countdown(secrets, targets):
    if not targets:
        print(LINE)
        print("No accounts saved.")
        print(LINE)
        return

    print(LINE)
    for idx, t in enumerate(targets):
        print(t)
        print(generate_totp(secrets[t]))
        if idx < len(targets) - 1:
            print(LINE)
    print(LINE)

    try:
        while True:
            rem = 30 - (int(time.time()) % 30)
            sys.stdout.write(f"\rTime left: {rem:2d}s   ")
            sys.stdout.flush()

            if rem == 1:
                time.sleep(1)
                sys.stdout.write("\rTime left:  0s   \n")
                sys.stdout.flush()
                print(LINE)
                print("TOTP expired.")
                print(LINE)
                break

            time.sleep(1)
    except KeyboardInterrupt:
        print(f"\n{LINE}\nStopped.\n{LINE}")


def main():
    args = sys.argv[1:]
    if not args:
        print(LINE)
        print("python totp.py new <title> <secret>")
        print("python totp.py all")
        print("python totp.py <title>")
        print(LINE)
        return

    cmd = args[0].lower()

    if cmd == "new":
        if len(args) < 3:
            print(LINE)
            print("Missing title or secret.")
            print(LINE)
            return
        try:
            save_secret(args[1], "".join(args[2:]))
        except Exception as e:
            print(LINE)
            print(f"Invalid secret: {e}")
            print(LINE)

    elif cmd == "all":
        secrets = load_secrets()
        show_totp_countdown(secrets, list(secrets.keys()))

    else:
        secrets = load_secrets()
        match = next((k for k in secrets if k.lower() == cmd), None)
        if match:
            show_totp_countdown(secrets, [match])
        else:
            print(LINE)
            print(f"'{args[0]}' not found.")
            print(LINE)


if __name__ == "__main__":
    main()