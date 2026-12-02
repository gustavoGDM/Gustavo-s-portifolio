"""Render the portfolio datasets into static HTML; JavaScript only filters existing content."""
import json
from html import escape
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


def dataset(name):
    return json.loads((DATA / f"{name}.json").read_text(encoding="utf-8"))


def tags(values):
    return '<ul class="tags">' + ''.join(f'<li>{escape(v)}</li>' for v in values) + '</ul>'


def options(label, values, field):
    choices = ''.join(f'<option>{escape(str(v))}</option>' for v in values)
    return f'<label>{label}<select aria-label="{label}" data-field="{field}"><option value="">All</option>{choices}</select></label>'


def controls(fields):
    return f'<div class="filters" hidden>{fields}<button type="button">Clear filters</button><output aria-live="polite"></output></div>'


def project(p, featured=False):
    title, year, region, role, body = (escape(p[k]) for k in ('title','period','location','role','scope'))
    attributes = '' if featured else (
        f' id="project-{escape(p["id"])}" data-item data-category="{escape(p["category"])}"'
        f' data-discipline="{escape("|".join(p["tags"]))}"')
    return (f'<details{attributes}><summary><span class="date">{year}</span><span>{title}</span></summary>'
            f'<div class="record"><p class="meta">{region} · {role}</p><p>{body}</p>{tags(p["tags"])}</div></details>')


def publication(p):
    authors = ', '.join(f'<strong>{escape(a)}</strong>' if a == 'Gustavo Dias Miguel' else escape(a) for a in p['authors'])
    doi, topic, journal, title, description, kind = (escape(p[k]) for k in ('doi','topic','journal','title','description','type'))
    year = int(p['year'])
    return (f'<article class="paper" data-item data-year="{year}" data-topic="{topic}">'
            f'<p class="meta">{year} · {kind} · {topic}</p><h3>{title}</h3><p class="journal">{journal}</p>'
            f'<p>{description}</p><p class="authors">{authors}</p><a href="https://doi.org/{doi}">DOI {doi}</a></article>')


def technology(t):
    link = f'<a href="{escape(t["url"])}">Product website</a>' if t['url'] else ''
    name, subtitle, app, body = (escape(t[k]) for k in ('name','subtitle','application','description'))
    return (f'<article class="product"><p class="meta">{app}</p><h3>{name}</h3><strong>{subtitle}</strong>'
            f'<p>{body}</p>{tags(t["tags"])}{link}</article>')


def render(template):
    projects, papers, products = (dataset(k) for k in ('projects','publications','technology'))
    categories = list(dict.fromkeys(p['category'] for p in projects))
    groups = []
    for category in categories:
        entries = ''.join(project(p) for p in projects if p['category'] == category)
        groups.append(f'<section data-group><h3>{escape(category)}</h3>{entries}</section>')
    filters = '<label>Search projects<input type="search" placeholder="e.g. seepage or PLAXIS" data-search></label>'
    filters += options('Category', categories, 'category')
    filters += options('Discipline', sorted({t for p in projects for t in p['tags']}), 'discipline')
    paper_filters = options('Year', sorted({p['year'] for p in papers}, reverse=True), 'year')
    paper_filters += options('Topic', sorted({p['topic'] for p in papers}), 'topic')
    sections = {
        'FEATURED': ''.join(project(p, featured=True) for p in projects if p['featured']),
        'PROJECTS': controls(filters) + ''.join(groups),
        'PUBLICATIONS': controls(paper_filters) + '<div class="papers">' + ''.join(publication(p) for p in sorted(papers, key=lambda p:p['date'], reverse=True)) + '</div>',
        'TECHNOLOGY': ''.join(technology(t) for t in products),
    }
    for name, content in sections.items():
        template = template.replace('<!-- ' + name + ' -->', content)
    return template
