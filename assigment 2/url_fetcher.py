import urllib.request
import urllib.error
from html.parser import HTMLParser
import re
import sys


DANGEROUS_WORDS = {"bomb", "kill", "murder", "terror", "terrorist", "terrorists", "terrorism"}


class TextExtractor(HTMLParser):
    SKIP_TAGS = {"script", "style", "noscript", "head"}

    def __init__(self):
        super().__init__()
        self.texts = []
        self._skip_depth = 0

    def handle_starttag(self, tag, attrs):
        if tag.lower() in self.SKIP_TAGS:
            self._skip_depth += 1

    def handle_endtag(self, tag):
        if tag.lower() in self.SKIP_TAGS:
            if self._skip_depth > 0:
                self._skip_depth -= 1

    def handle_data(self, data):
        if self._skip_depth == 0:
            stripped = data.strip()
            if stripped:
                self.texts.append(stripped)

    def get_text(self):
        return " ".join(self.texts)


def count_dangerous_words(text):
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())
    return sum(1 for w in words if w in DANGEROUS_WORDS)


def fetch_url(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.5",
    }
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as response:
        content_type = response.headers.get("Content-Type", "")
        data = response.read()
    return data, content_type


def is_html_utf8(content_type, data):
    ct_lower = content_type.lower()
    if "text/html" not in ct_lower:
        return False
    if "utf-8" in ct_lower or "utf8" in ct_lower:
        return True
    try:
        data.decode("utf-8")
        return True
    except UnicodeDecodeError:
        return False


def save_contents(path, data):
    with open(path, "wb") as f:
        f.write(data)


def main():
    url = input("Give me a valid URL to download?").strip()

    try:
        data, content_type = fetch_url(url)
    except Exception:
        print(f"Error opening url: {url}")
        sys.exit(1)

    if is_html_utf8(content_type, data):
        html_text = data.decode("utf-8", errors="replace")
        parser = TextExtractor()
        parser.feed(html_text)
        visible_text = parser.get_text()
        count = count_dangerous_words(visible_text)
        print(f"Number of dangerous words: {count}")
    else:
        print("Doesn't appear to be an HTML file with utf-8 encoding.")

    path = input("Give me a valid path to save the contents?").strip()
    if not path:
        print("Saving failed.")
        sys.exit(1)

    try:
        save_contents(path, data)
        print(f"Saving succeeded to: {path}")
    except Exception:
        print("Saving failed.")
        sys.exit(1)


if __name__ == "__main__":
    main()