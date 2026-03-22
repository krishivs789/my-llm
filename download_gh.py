import urllib.request
import json
import zipfile
import os
import io

# Get latest release data
url = "https://api.github.com/repos/cli/cli/releases/latest"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req) as response:
    data = json.loads(response.read().decode())

# Find windows amd64 zip asset
download_url = None
for asset in data['assets']:
    if 'windows_amd64.zip' in asset['name']:
        download_url = asset['browser_download_url']
        break

if download_url:
    print(f"Downloading {download_url}...")
    req = urllib.request.Request(download_url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req) as response:
        with zipfile.ZipFile(io.BytesIO(response.read())) as z:
            z.extractall("d:/Projects/LLM/my-llm/")
    print("Downloaded and extracted gh")
else:
    print("Failed to find asset URL.")
