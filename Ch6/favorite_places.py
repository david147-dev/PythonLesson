favorite_places = {
    'david': ['bagan', 'inle lake', 'mandalay'],
    'emma': ['paris', 'rome'],
    'leo': ['kyoto'],
}

for name, places in favorite_places.items():
    print(f"\n{name.title()}'s favorite places are:")
    for place in places:
        print(f"\t{place.title()}")