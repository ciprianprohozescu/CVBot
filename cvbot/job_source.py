from __future__ import annotations

from pathlib import Path

import requests
from bs4 import BeautifulSoup
from markdownify import markdownify as md

from cvbot.io_utils import read_text_file
from cvbot.models import JobPosting


def job_from_text_file(path: Path) -> JobPosting:
    return JobPosting(raw_text=read_text_file(path))


def job_from_url(url: str, timeout: int = 25) -> JobPosting:
    resp = requests.get(url, timeout=timeout)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")
    text = md(str(soup))
    return JobPosting(raw_text=text, url=url)

