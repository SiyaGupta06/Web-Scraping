from bs4 import BeautifulSoup
from urllib.parse import urljoin


class HTMLParser:

    def extract_links(
        self,
        html: str,
        base_url: str
    ) -> list[str]:

        soup = BeautifulSoup(
            html,
            "lxml"
        )

        links = []

        for tag in soup.find_all(
            "a",
            href=True
        ):

            absolute_url = urljoin(
                base_url,
                tag["href"]
            )

            links.append(
                absolute_url
            )

        return links
    
    def extract_title(self, html: str) -> str:
     soup = BeautifulSoup(
        html,
        "lxml"
    )

     if soup.title:
        return " ".join(
          soup.title.get_text().split()
        )

     return "No Title"
 
    def extract_page_data(
     self,
     html: str
    ) -> dict:

     soup = BeautifulSoup(
        html,
        "lxml"
     )

     headings = []

     for tag in soup.find_all(
        ["h1", "h2", "h3"]
     ):

        text = " ".join(
            tag.get_text().split()
        )

        if text:
            headings.append(text)

     paragraphs = []

     for tag in soup.find_all("p"):

        text = " ".join(
            tag.get_text().split()
        )

        if text:
            paragraphs.append(text)

     return {
        "headings": headings,
        "paragraphs": paragraphs
     }