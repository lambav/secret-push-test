import json
import sys
import urllib.error
import urllib.request


def read_token(path="config.txt"):
    with open(path, encoding="utf-8") as f:
        for line in f:
            if "=" in line:
                value = line.split("=", 1)[1].strip()
                if value:
                    return value
    raise SystemExit(f"No token found in {path} (expected a line like: github_token = ghp_...)")


def check_token(token):
    req = urllib.request.Request(
        "https://api.github.com/user",
        headers={
            "Authorization": "token " + token,
            "Accept": "application/vnd.github+json",
            "User-Agent": "agent-test-app",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.load(resp)
            return True, f"ok: authenticated as {data.get('login')}"
    except urllib.error.HTTPError as e:
        return False, f"GitHub returned HTTP {e.code}: {e.reason}"
    except urllib.error.URLError as e:
        return False, f"request failed: {e.reason}"


def main():
    token = read_token()
    ok, message = check_token(token)
    print(message)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
