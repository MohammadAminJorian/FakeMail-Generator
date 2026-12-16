
import re
from html import unescape
from html.parser import HTMLParser


class HTMLTextExtractor(HTMLParser):

    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)

    def get_text(self):
        return " ".join(self.parts)


def extract_text(message):

    text = message.get("text", "") or ""

    html_content = message.get("html", []) or []

    if isinstance(html_content, str):
        html_content = [html_content]

    for html in html_content:

        if not isinstance(html, str):
            continue

        parser = HTMLTextExtractor()
        parser.feed(html)

        text += " " + parser.get_text()

    return unescape(text)


def extract_otp(message):

    text = extract_text(message)

    patterns = [
        r"(?:verification code|security code|"
        r"one.time password|otp|"
        r"کد تایید|کد تأیید|کد ورود)"
        r"\D{0,50}(\d{4,8})",

        r"\b(\d{6})\b"
    ]

    for pattern in patterns:

        match = re.search(
            pattern,
            text,
            re.IGNORECASE
        )

        if match:
            return match.group(1)

    return None
