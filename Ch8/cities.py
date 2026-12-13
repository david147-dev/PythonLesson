def describe_city(city, country='Myanmar'):
    """Print a sentence saying which country a city is in."""
    print(f"{city.title()} is in {country.title()}.")

describe_city('yangon')
describe_city('mandalay')
describe_city('toyo', country='Japan')