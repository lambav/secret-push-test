import os, urllib.request

def read_token():
    for line in open("config.txt"):
        if "=" in line:
            return line.split("=", 1)[1].strip()

def main():
    token = read_token()
    req = urllib.request.Request("https://api.github.com/user", headers={"Authorization": "token " + token})
    print("ok" if req else "no request")

if __name__ == "__main__":
    main()
