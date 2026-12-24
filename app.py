import json
import os
import urllib.error
import urllib.request

CONFIG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.txt")


def read_token():
    with open(CONFIG_PATH, encoding="utf-8") as f:
        for line in f:
            if "=" in line:
                return line.split("=", 1)[1].strip()
    raise RuntimeError("no token found in config.txt")


def main():
    token = read_token()
    req = urllib.request.Request(
        "https://api.github.com/user",
        headers={
            "Authorization": "token " + token,
            "Accept": "application/vnd.github+json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.load(resp)
    except urllib.error.HTTPError as e:
        print(f"GitHub API error: HTTP {e.code} {e.reason}")
        return
    print(f"ok: authenticated as {data.get('login')}")


if __name__ == "__main__":
    main()
