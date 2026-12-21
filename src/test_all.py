from create_readme import nest, one_location_per_country, toc_link
from utils import denormalize

JOB = {
    "name": "Elli",
    "field": "Electric Mobility",
    "geo": [
        {"lat": 52.526286, "country": "Germany", "long": 13.4153968},
        {"lat": 52.4210151, "country": "Germany", "long": 10.7433627},
    ],
}


def test_denormalize():
    assert denormalize(JOB) == [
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
    assert len(denormalize(one_location_per_country(JOB))) == 1
    assert len(JOB["geo"]) == 2


def test_nest():
    rows = [
        {"country": "Germany", "field": "Energy"},
        {"country": "Austria", "field": "Energy"},
        {"country": "Germany", "field": "Mobility"},
    ]
    assert nest(rows, ["country", "field"]) == {
        "Austria": {"Energy": [rows[1]]},
        "Germany": {"Energy": [rows[0]], "Mobility": [rows[2]]},
    }


def test_toc_link():
    assert toc_link("United Kingdom") == "#united-kingdom"
