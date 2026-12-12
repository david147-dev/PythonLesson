cities = {
    'yangon': {
        'country': 'myanmar',
        'population': 5600000,
        'fact': 'It is the commerical city of Myanmar.',
    },
    'tokyo': {
        'country': 'japan',
        'population': 14000000,
        'fact': 'It is the capital of Japan.',
    },
    'paris': {
        'country': 'france',
        'population': 2100000,
        'fact': 'The Eiffel Tower was built there in 1889.',
    },
}

for city, info in cities.items():
    print(f"\n{city.title()}:")
    print(f"\tCountry: {info['country'].title()}")
    print(f"\tPopulation: about {info['population']:,}")
    print(f"\tFact: {info['fact']}")