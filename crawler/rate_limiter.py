import time
from urllib.parse import urlparse


class RateLimiter:
    def __init__(self, delay_seconds: float = 1.0):
        self.delay_seconds = delay_seconds
        self.last_request_time: dict[str, float] = {}

    def wait_if_needed(self, url: str) -> None:
        domain = urlparse(url).netloc

        now = time.time()

        last_time = self.last_request_time.get(domain)

        if last_time is not None:
            elapsed = now - last_time

            if elapsed < self.delay_seconds:
                time.sleep(
                    self.delay_seconds - elapsed
                )

        self.last_request_time[domain] = time.time()