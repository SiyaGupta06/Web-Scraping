from dataclasses import dataclass


@dataclass
class DemographicRecord:
    country: str | None = None
    state: str | None = None
    city: str | None = None

    population: int | None = None

    literacy_rate: float | None = None

    death_rate: float | None = None

    growth_rate: float | None = None

    source_url: str | None = None