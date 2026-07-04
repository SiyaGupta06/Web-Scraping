from extractors.demographic_extractor import (
    DemographicExtractor
)

text = """
Population: 4,200,000
Literacy Rate: 81.5
Death Rate: 6.2
Growth Rate: 3.4
"""

extractor = DemographicExtractor()

print(
    extractor.extract_all(text)
)