import json
import os
import urllib.request

HEADERS = {"Authorization": f"token {TOKEN}", "User-Agent": USERNAME} if TOKEN else {"User-Agent": USERNAME}


def fetch_json(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))
