from urllib.parse import urlparse

from crawler.fetcher import HTTPFetcher
from crawler.parser import HTMLParser
from models.crawl_record import CrawlRecord
from extractors.demographic_extractor import (
    DemographicExtractor
)

class WebCrawler:

    def __init__(
        self,
        max_depth: int = 2
    ):
        self.max_depth = max_depth

        self.visited: set[str] = set()

        self.fetcher = HTTPFetcher()

        self.parser = HTMLParser()
        
        self.extractor = DemographicExtractor()
        
        self.records: list[CrawlRecord] = []
    
    def normalize_url(
    self,
    url: str
    ) -> str:
        url = url.rstrip("/")

        if url.endswith("/index.html"):
         url = url[:-11]

        return url
   
    
    def crawl(
        self,
        url: str,
        depth: int = 0
    ):
        url = self.normalize_url(url) 
        if depth > self.max_depth:
            return

        if url in self.visited:
            return

        self.visited.add(url)

        print(
            f"[Depth {depth}] Visiting: {url}"
        )

        html = self.fetcher.fetch(url)
        
        if not html:
            return
        title = self.parser.extract_title(
         html
        )
        page_data = self.parser.extract_page_data(
          html
        )
        text_content = " ".join(
         page_data["paragraphs"]
        )

        demographics = (
         self.extractor.extract_all(
           text_content
         )
        )
        if any(
          value is not None
          for value in demographics.values()
        ):
          print(
          f"Demographics found: "
          f"{demographics}"
        )
        
        record = CrawlRecord(
         url=url,
         title=title,
         depth=depth,
         headings=page_data["headings"],
         paragraphs=page_data["paragraphs"]
        )  

        self.records.append(record)
        print(
        f"[Depth {depth}] "
        f"{title}"
       )


        links = self.parser.extract_links(
            html,
            url
        )

        base_domain = urlparse(url).netloc

        for link in links:

            if (
                urlparse(link).netloc
                == base_domain
            ):
                self.crawl(
                    link,
                    depth + 1
                )

    def close(self):
        self.fetcher.close()