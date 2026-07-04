from dataclasses import dataclass


@dataclass
class CrawlRecord:
    url: str
    title: str
    depth: int

    headings: list[str]

    paragraphs: list[str]