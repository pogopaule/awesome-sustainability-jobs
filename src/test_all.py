from generate import denormalize, one_location_per_country, toc_link

COMPANY = {
    "name": "Elli",
    "field": "Electric Mobility",
    "geo": [
        {"lat": 52.526286, "country": "Germany", "long": 13.4153968},
        {"lat": 52.4210151, "country": "Germany", "long": 10.7433627},
    ],
}


def test_denormalize():
    assert denormalize(COMPANY) == [
        {
            "name": "Elli",
            "field": "Electric Mobility",
            "country": "Germany",
            "geo": {"lat": 52.526286, "long": 13.4153968},
        },
        {
            "name": "Elli",
            "field": "Electric Mobility",
            "country": "Germany",
            "geo": {"lat": 52.4210151, "long": 10.7433627},
        },
    ]


def test_one_location_per_country():
    assert len(denormalize(one_location_per_country(COMPANY))) == 1
    assert len(COMPANY["geo"]) == 2


def test_toc_link():
    assert toc_link("United Kingdom") == "#united-kingdom"
