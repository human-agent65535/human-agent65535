"""Keep the release links in README.md up to date."""
import json
import os
import re
import urllib.request
from pathlib import Path

README = Path(__file__).resolve().parent.parent / "README.md"
page = README.read_text()
for repo in sorted(set(re.findall(r"<!-- release:([\w-]+) -->", page))):
    head = {"User-Agent": "release-links"}
    if token := os.environ.get("GITHUB_TOKEN"):
        head["Authorization"] = f"Bearer {token}"
    url = f"https://api.github.com/repos/human-agent65535/{repo}/releases/latest"
    release = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=head), timeout=30))
    page = re.sub(rf"(<!-- release:{repo} -->).*?(<!-- /release -->)", lambda m: f"{m[1]}[{release['tag_name']}]({release['html_url']}){m[2]}", page)
README.write_text(page)
