import httpx

from crawler.rate_limiter import RateLimiter


class HTTPFetcher:
    def __init__(
        self,
        timeout: float = 10.0,
        max_response_size: int = 5 * 1024 * 1024,
        rate_limit_delay: float = 1.0,
    ):
        self.timeout = timeout
        self.max_response_size = max_response_size

        self.rate_limiter = RateLimiter(
            rate_limit_delay
        )

        self.client = httpx.Client(
            timeout=self.timeout,
            headers={
                "User-Agent": (
                    "DemographicCrawler/1.0"
                )
            },
            follow_redirects=True,
        )

    def fetch(self, url: str) -> str | None:

        try:
            self.rate_limiter.wait_if_needed(url)

            response = self.client.get(url)

            response.raise_for_status()

            content_length = response.headers.get(
                "Content-Length"
            )

            if (
                content_length
                and int(content_length)
                > self.max_response_size
            ):
                raise ValueError(
                    "Response exceeds size limit"
                )

            return response.text

        except Exception as exc:

            print(
                f"Failed to fetch {url}: {exc}"
            )

            return None

    def close(self) -> None:
        self.client.close()