"""Send one compact WPS IM message for the latest published Chinese digest."""

import json
import os
import re
from datetime import date
from http.client import HTTPSConnection
from pathlib import Path
from urllib.parse import urlsplit


def digest_message(post: Path) -> str:
    day = date.fromisoformat(post.name[:10])
    text = post.read_text(encoding="utf-8")
    titles = re.findall(r'^<a id="item-[^"]+"></a>\s*\n#{2,3} (.+?) ⭐', text, re.M)
    if not titles:
        raise SystemExit("No digest entries found. Skipping notification.")

    lines = [f"Horizon 每日速递 · {day}（共 {len(titles)} 条）", ""]
    for index, title in enumerate(titles[:5], 1):
        title = re.sub(r"^\[(.*)\]\(.*\)$", r"\1", title)
        title = re.sub(r"\\([^\w\s])", r"\1", title).replace("@", "＠")
        if len(title) > 70:
            title = title[:69] + "…"
        lines.append(f"{index}. {title}")
    url = f"https://zxianc.github.io/Horizon/{day:%Y/%m/%d}/summary-zh.html"
    return "\n".join([*lines, "", "阅读完整日报", url])


def send_message(message: str) -> None:
    endpoint = urlsplit(os.environ["HORIZON_WEBHOOK_URL"].strip())
    if endpoint.scheme != "https" or endpoint.hostname != "365.kdocs.cn" or not endpoint.query:
        raise SystemExit("Invalid WPS IM webhook configuration.")
    payload = {"msgtype": "text", "text": {"content": message}}
    connection = HTTPSConnection(endpoint.hostname, timeout=30)
    try:
        connection.request(
            "POST",
            f"{endpoint.path}?{endpoint.query}",
            json.dumps(payload, ensure_ascii=False).encode(),
            {"Content-Type": "application/json; charset=utf-8"},
        )
        response = connection.getresponse()
        if response.status != 200:
            raise SystemExit(f"WPS IM returned HTTP {response.status}.")
        result = json.load(response)
    finally:
        connection.close()
    code = result.get("errcode", result.get("code"))
    if code not in (0, "0") and not (code is None and result.get("result") == "ok"):
        raise SystemExit(f"Unconfirmed WPS IM delivery: code={code}, fields={list(result)}")
    print("WPS IM accepted the digest.")


if __name__ == "__main__":
    latest = max(Path("archive/_posts").glob("????-??-??-summary-zh.md"))
    print(f"Sending {latest.name}")
    send_message(digest_message(latest))
