# Awesome Sustainability Jobs

A curated list of companies in the sustainability sector with jobs for devs.

> The best minds of our generation are thinking about ~~how to make people click on ads~~ climate change\
> [Electricity Maps](https://www.electricitymaps.com/)

**This project needs your help** and [contributions](https://github.com/pogopaule/awesome-sustainability-jobs/blob/main/CONTRIBUTING.md):
- Share this project with others
- Add a link to [the backlog](https://pad.disroot.org/p/awesome-sustainability-jobs)
- Fix broken links
- Review links in the [backlog](https://pad.disroot.org/p/awesome-sustainability-jobs) and [add them](https://github.com/pogopaule/awesome-sustainability-jobs/blob/main/src/data.yaml) to this project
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
