from crawler.crawler import WebCrawler
from storage.json_storage import JSONStorage
crawler = WebCrawler(
    max_depth=3
)

crawler.crawl(
    "https://books.toscrape.com"
)

JSONStorage.save(
    "output/pages.json",
    crawler.records
)

crawler.close()

print(
    f"\nVisited "
    f"{len(crawler.visited)} pages"
)