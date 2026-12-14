#!/bin/python3


import argparse
import getpass
import json
import os
import sys

import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def parse_args():
    parser = argparse.ArgumentParser(
        description="Connect to a network device with -u <username> -h <host> [-p <port>]"
    )
    parser.add_argument("-h", "--host", required=True, help="Device hostname or IP address")
    parser.add_argument("-u", "--username", required=True, help="Login username")
    parser.add_argument("-p", "--port", type=int, default=443, help="HTTPS port (default: 443)")
    parser.add_argument(
        "--insecure",
        action="store_true",
        help="Skip TLS certificate verification (lab use only)",
    )
    return parser.parse_args()


def resolve_password():
    """Prefer the CLI value, then an env var, then a hidden prompt."""
    env_password = os.environ.get("DEVICE_PASSWORD")
    if env_password:
        return env_password
    return getpass.getpass("Password: ")


def fetch_interfaces(host, port, username, password, verify):
    url = f"https://{host}:{port}/restconf/data/ietf-interfaces:interfaces"
    headers = {"Accept": "application/yang-data+json"}
    response = requests.get(
        url,
        auth=(username, password),
        headers=headers,
        verify=verify,
        timeout=10,
    )
    response.raise_for_status()
    return response.json()


def main():
    args = parse_args()
    password = resolve_password()

    try:
        data = fetch_interfaces(
            args.host, args.port, args.username, password, verify=not args.insecure
        )
    except requests.exceptions.HTTPError as err:
        print(f"HTTP error: {err}", file=sys.stderr)
        return 1
    except requests.exceptions.RequestException as err:
        print(f"Connection failed: {err}", file=sys.stderr)
        return 1

    print(json.dumps(data, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
