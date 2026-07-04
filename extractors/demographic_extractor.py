import re


class DemographicExtractor:

    def extract_population(self, text: str):
        match = re.search(
            r"Population[:\s]+([\d,]+)",
            text,
            re.IGNORECASE
        )

        if match:
            return int(
                match.group(1).replace(",", "")
            )

        return None

    def extract_literacy_rate(self, text: str):
        match = re.search(
            r"Literacy Rate[:\s]+([\d.]+)",
            text,
            re.IGNORECASE
        )

        if match:
            return float(match.group(1))

        return None

    def extract_death_rate(self, text: str):
        match = re.search(
            r"Death Rate[:\s]+([\d.]+)",
            text,
            re.IGNORECASE
        )

        if match:
            return float(match.group(1))

        return None

    def extract_growth_rate(self, text: str):
        match = re.search(
            r"Growth Rate[:\s]+([\d.]+)",
            text,
            re.IGNORECASE
        )

        if match:
            return float(match.group(1))

        return None

    def extract_all(self, text: str):
        return {
            "population": self.extract_population(text),
            "literacy_rate": self.extract_literacy_rate(text),
            "death_rate": self.extract_death_rate(text),
            "growth_rate": self.extract_growth_rate(text),
        }