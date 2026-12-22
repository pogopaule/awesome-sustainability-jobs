# Awesome Sustainability Jobs

A curated list of sustainability companies that hire developers. It also lists [job portals](#job-portals) specialised in sustainability jobs.

> The best minds of our generation are thinking about ~~how to make people click on ads~~ climate change\
> [Electricity Maps](https://www.electricitymaps.com/)

**This project needs your help** and [contributions](https://github.com/pogopaule/awesome-sustainability-jobs/blob/main/CONTRIBUTING.md):
- Share this project with others
- [Suggest a company or job board](https://github.com/pogopaule/awesome-sustainability-jobs/issues/new?template=suggest-company.yml)
- Fix broken links
- [Add companies](https://github.com/pogopaule/awesome-sustainability-jobs/blob/main/src/data.yaml) to this project yourself
- Suggest structural improvements by opening a pull request with changes to [template.md](https://github.com/pogopaule/awesome-sustainability-jobs/blob/main/src/template.md)

Not able to work on sustainability in a full-time job? Check out this list of [open source projects](https://github.com/protontypes/open-sustainable-technology).

---

## All companies on a map

[![preview image of map](map.jpg)](https://pogopaule.github.io/awesome-sustainability-jobs/map/)

[Show companies on a map](https://pogopaule.github.io/awesome-sustainability-jobs/map/) 🗺️

## All companies in a list

{% for country, _ in companies|groupby("country", case_sensitive=True) -%}
- [{{country}}]({{toc_link(country)}})
{% endfor -%}
- [Job portals](#job-portals)

{% for country, companiesByCountry in companies|groupby("country", case_sensitive=True) -%}
### {{country}}

{% for field, companiesByField in companiesByCountry|groupby("field", case_sensitive=True) -%}
#### {{field}}

| company | reviews | description | sp[*](#Legend)| re[*](#Legend) |
| - | - | - | - | - |
{% for company in companiesByField -%}
| [{{company.name}}]({{company.website}}) | {% if company.review %}[reviews]({{company.review}}){% endif %} | {{company.description}} | {% if company.speculative %}✅{% endif %} | {% if company.remote %}✅{% endif %} |
{% endfor %}

{% endfor %}

{% endfor %}

#### Legend

* sp: speculative applications accepted
* re: has at least one remote job offering

## Job portals

{% for country, jobportalsByCountry in jobportals|groupby("country", case_sensitive=True) -%}
### {{country}}

{% for jobportal in jobportalsByCountry -%}
* [{{jobportal.name}}]({{jobportal.website}})
{% endfor %}

{% endfor %}
