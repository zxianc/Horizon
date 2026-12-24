"""Deliver complete published Chinese digests as WPS IM Markdown messages."""

import html
import json
import os
import re
import time
from datetime import date
from http.client import HTTPSConnection
from pathlib import Path
from urllib.parse import urlsplit

from src.ai.markdown_utils import clean_app_summary_markdown


# WPS allows 5000 characters per message. Reserve space for date and pagination.
BODY_LIMIT = 4800


def split_article(article: str):
    """Only split oversized articles, preferring paragraph and sentence breaks."""
    while len(article) > BODY_LIMIT:
        end = article.rfind("\n\n", 0, BODY_LIMIT)
        if end < BODY_LIMIT // 2:
            end = max(article.rfind(mark, 0, BODY_LIMIT) + 1 for mark in "\n。！？ ")
        if end < BODY_LIMIT // 2:
            end = BODY_LIMIT
        yield article[:end].rstrip()
        article = article[end:].lstrip()
    if article:
        yield article


def digest_messages(post: Path) -> list[str]:
    day = date.fromisoformat(post.name[:10])
    text = post.read_text(encoding="utf-8")
    # Keep the full articles, omitting the duplicate, page-local table of contents.
    sections = re.split(r"^## (.+)$", text, flags=re.M)
    articles = []
    for category, section in zip(sections[1::2], sections[2::2]):
        for item in re.split(r'^<a id="item-[^"]+"></a>\n', section, flags=re.M)[1:]:
            item = item.strip().removesuffix("{% endraw %}").strip().removesuffix("---")
            body = html.unescape(clean_app_summary_markdown(item.strip()))
            # Prevent quoted source text from triggering WPS mentions.
            body = re.sub(r"<(?=/?at\b)", "＜", body, flags=re.I)
            body = body.replace("`", "").replace("\n- ", "  \n- ")
            number = len(articles) + 1
            articles.append(f"### {number} · {category}　{body.removeprefix('### ')}")
    if not articles:
        raise SystemExit("No digest entries found. Skipping notification.")

    pages = []
    for article in articles:
        for chunk in split_article(article):
            if pages and len(pages[-1]) + 2 + len(chunk) <= BODY_LIMIT:
                pages[-1] += "\n\n" + chunk
            else:
                pages.append(chunk)
    return [
        f"## Horizon 每日速递 · {day}\n\n> 共 {len(articles)} 条 · {index}/{len(pages)}\n\n{page}"
        for index, page in enumerate(pages, 1)
    ]


def send_message(message: str) -> None:
    endpoint = urlsplit(os.environ["HORIZON_WEBHOOK_URL"].strip())
    if endpoint.scheme != "https" or endpoint.hostname != "365.kdocs.cn" or not endpoint.query:
        raise SystemExit("Invalid WPS IM webhook configuration.")
    payload = {"msgtype": "markdown", "markdown": {"text": message}}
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


if __name__ == "__main__":
    latest = max(Path("archive/_posts").glob("????-??-??-summary-zh.md"))
    messages = digest_messages(latest)
    start = int(os.getenv("START_PART") or 1)
    if not 1 <= start <= len(messages):
        raise SystemExit("Invalid starting part.")
    print(f"Sending {latest.name} in {len(messages)} parts", flush=True)
    for index, message in enumerate(messages[start - 1:], start):
        if index > start:
            time.sleep(3.2)  # Stay below 20 messages per minute.
        send_message(message)
        print(f"WPS IM accepted {index}/{len(messages)}", flush=True)
