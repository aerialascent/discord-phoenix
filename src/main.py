import hashlib
import io
import json
import platform
import sys
import tarfile
import urllib.request

import brotli

system = {"Windows": "win", "Darwin": "osx", "Linux": "linux"}[platform.system()]
arch = {"x86_64": "x64", "amd64": "x64", "arm64": "arm64", "aarch64": "arm64"}[platform.machine().lower()]
print(f"you're on: {system} ({arch})")

def g(url): return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "discord-phoenix"})).read()

full = json.loads(
  g(f"https://updates.discord.com/distributions/phoenix/manifests/latest?platform={system}&arch={arch}&channel=development")
)["full"]

data = g(full["url"])

if hashlib.sha256(data).hexdigest() != full["package_sha256"]:
  sys.exit("hash mismatch")

out = f"discord-phoenix-{'.'.join(map(str, full['host_version']))}-{system}-{arch}"

with tarfile.open(fileobj=io.BytesIO(brotli.decompress(data))) as tar:
  tar.extractall(out)

print(f"folder saved to {out}")