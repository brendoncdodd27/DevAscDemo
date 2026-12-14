#!/bin/python3

import argparse
import getpass
import os
import sys
import urllib3

def parse_args():
    parser = argparse.ArgumentParser(
        description="Connect to a network device with host, username, and password."
    )
    parser.add_argument("-H", "--host", required=True, help="Device hostname or IP address")
    parser.add_argument("-u", "--username", required=True, help="Login username")
    parser.add_argument("--port", type=int, default=443, help="HTTPS port (default: 443)")
    parser.add_argument(
        "--tlsverify",
        action="store_true",
        help="Use TLS certificate verification, otherwise skip it (lab use only)",
    )
    args = parser.parse_args()

    if not args.tlsverify:
        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

    return args


def resolve_password():
    """Prefer the CLI value, then an env var, then a hidden prompt."""
    env_password = os.environ.get("DEVICE_PASSWORD")
    if env_password:
        return env_password
    return getpass.getpass("Password: ")

def main():
    args = parse_args()
    password = resolve_password()

    if args.host:
        print(f"Host: {args.host}:{args.port}")
    else:
        print("No host provided.")

    if args.username:
        print(f"Username provided: {args.username}")
    else:
        print("No username")

    if password:
        print(f"Password provided. Length {len(password)}")
    else:
        print("No password provided. Set DEVICE_PASSWORD or provide one on the CLI when prompted.")

    if args.tlsverify:
        print("TLS certificate verification enabled.")
    else:
        print("Skipping TLS certificate verification.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
