#!/bin/python3

import sys

sys.path.append("../..")

import requests

import tools


def refresh_existing_tokens(
    host, port, access_token, refresh_token, verify=True
) -> tuple[str, str]:
    url = f"https://{host}:{port}/api/fmc_platform/v1/auth/refreshtoken"
    headers = {
        "X-auth-access-token": access_token,
        "X-auth-refresh-token": refresh_token,
    }

    response = requests.post(
        url,
        headers=headers,
        verify=verify,
    )
    response.raise_for_status()

    access_token = response.headers.get("X-auth-access-token", "")
    refresh_token = response.headers.get("X-auth-refresh-token", "")

    return access_token, refresh_token


def basic_auth(
    host, username, password, port=443, verify=True
) -> tuple[str, str]:
    url = f"https://{host}:{port}/api/fmc_platform/v1/auth/generatetoken"
    response = requests.post(
        url,
        auth=(username, password),
        verify=verify,
    )
    response.raise_for_status()

    access_token = response.headers.get("X-auth-access-token", "")
    refresh_token = response.headers.get("X-auth-refresh-token", "")

    return access_token, refresh_token


def get_tokens_from_file(tokensfilename="tokens"):
    access_token = ""
    refresh_token = ""
    try:
        with open(tokensfilename, "r") as tokensfile:
            for line in tokensfile:
                line = line.rstrip("\n").split()
                if line[0] == "access-token":
                    access_token = line[1]
                if line[0] == "refresh-token":
                    refresh_token = line[1]
    except FileNotFoundError:
        return "", ""

    return access_token, refresh_token


def write_tokens_to_file(access_token, refresh_token, tokensfilename="tokens"):
    with open(tokensfilename, "w") as tokensfile:
        tokensfile.write(f"access-token {access_token}\n")
        tokensfile.write(f"refresh-token {refresh_token}\n")


def authenticate(
    host,
    username,
    password,
    access_token="",
    refresh_token="",
    port=443,
    verify=True,
) -> tuple[str, str]:
    if access_token and refresh_token:
        access_token, refresh_token = refresh_existing_tokens(
            host, port, access_token, refresh_token, verify
        )
    else:
        access_token, refresh_token = basic_auth(
            host, username, password, port=port, verify=verify
        )
    write_tokens_to_file(access_token, refresh_token)
    return access_token, refresh_token


def main():
    args = tools.parse_args()
    password = tools.resolve_password()
    access_token, refresh_token = get_tokens_from_file()

    if access_token and refresh_token:
        print("Got tokens from file.")
        print(
            f"Tokens:\n\tAccess Token: {access_token}\n\tRefresh Token: {refresh_token}"
        )

    print("Authenticating.")
    try:
        access_token, refresh_token = authenticate(
            args.host,
            args.username,
            password,
            access_token,
            refresh_token,
            verify=args.tlsverify,
        )
    except requests.HTTPError as e:
        print(f"\tException raised. {e}")
        access_token, refresh_token = "", ""
    print(
        f"Tokens:\n\tAccess Token: {access_token}\n\tRefresh Token: {refresh_token}"
    )

    print("Explicitly authenticating with Basic Auth, even if we have tokens.")
    try:
        access_token, refresh_token = authenticate(
            args.host, args.username, password, "", "", verify=args.tlsverify
        )
    except requests.HTTPError as e:
        print(f"\tException raised. {e}")
    print(
        f"Tokens:\n\tAccess Token: {access_token}\n\tRefresh Token: {refresh_token}"
    )

    return 0


if __name__ == "__main__":
    sys.exit(main())
