def city_country(city, country):
    """Return a string like 'Santiago, Chile'."""
    return f"{city.title()}, {country.title()}"

city1 = city_country('santiago', 'chile')
city2 = city_country('yangon', 'myanmar')
city3 = city_country('tokyo', 'japan')

print(city1)
print(city2)
print(city3)