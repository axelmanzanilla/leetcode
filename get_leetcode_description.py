#!/usr/bin/env python3)
import html
import json
import re
import sys
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

QUERY = """
query questionData($titleSlug: String!) {
  question(titleSlug: $titleSlug) {
    questionFrontendId
    title
    difficulty
    content
  }
}
"""


class MarkdownParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.in_code = False

    def handle_starttag(self, tag, attrs):
        if tag in {"p", "div", "ul", "ol", "pre"}:
            self.nl()
        elif tag == "li":
            self.nl()
            self.parts.append("- ")
        elif tag in {"br", "tr"}:
            self.nl()
        elif tag == "code":
            self.in_code = True
            self.parts.append("`")
        elif tag == "strong":
            self.parts.append("**")
        elif tag == "sup":
            self.parts.append("^")
        elif tag == "sub":
            self.parts.append("_")

    def handle_endtag(self, tag):
        if tag == "code":
            self.parts.append("`")
            self.in_code = False
        elif tag == "strong":
            self.parts.append("**")
        elif tag in {"p", "div", "li", "ul", "ol", "pre"}:
            self.nl()

    def handle_data(self, data):
        self.parts.append(data if self.in_code else re.sub(r"\s+", " ", data))

    def nl(self):
        if self.parts and not self.parts[-1].endswith("\n"):
            self.parts.append("\n")

    def markdown(self):
        text = "".join(self.parts)
        text = re.sub(r"[ \t]+\n", "\n", text)
        text = re.sub(r"\n{3,}", "\n\n", text)
        return html.unescape(text).strip()


def to_markdown(content):
    parser = MarkdownParser()
    parser.feed(content)
    return parser.markdown()


def fetch(slug):
    body = json.dumps({"query": QUERY, "variables": {"titleSlug": slug}}).encode()
    req = urllib.request.Request(
        "https://leetcode.com/graphql/",
        data=body,
        headers={
            "Content-Type": "application/json",
            "Referer": f"https://leetcode.com/problems/{slug}/",
            "User-Agent": "Mozilla/5.0",
        },
    )
    with urllib.request.urlopen(req) as res:
        question = json.loads(res.read())["data"]["question"]
    if not question:
        raise SystemExit(f"Problem not found: {slug}")
    return question


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: ./get_leetcode_description.py <slug>")

    slug = sys.argv[1].strip().strip("/")
    question = fetch(slug)
    markdown = (
        f"# {question['questionFrontendId']}. {question['title']}\n"
        f"Difficulty: {question['difficulty']}\n\n"
        f"{to_markdown(question['content'])}\n"
    )
    path = Path("problems") / slug / "description.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        file.write(markdown)


if __name__ == "__main__":
    main()
