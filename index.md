---
layout: home
title: RF & Antenna Systems Engineer
description: Min-Gi Kim works on mobile antennas, adaptive impedance tuning, RF hardware validation, and UWB receiver development.
---

{% assign profile = site.data.profile %}
{% assign technical_notes = site.notes | where: "published", true | where_exp: "note", "note.kind != 'perspective'" | sort: "date" | reverse %}
{% assign publications = site.data.publications | where: "featured", true %}

<section class="portfolio-intro" aria-labelledby="masthead-title">
  <h1 id="masthead-title">{{ profile.name | escape }}</h1>
  <div class="portfolio-intro__role">
    <p><strong>RF &amp; Antenna Systems Engineer</strong></p>
    <p>Mobile antennas, RF hardware validation, and UWB receivers.</p>
  </div>
  <div class="portfolio-actions">
    <a class="portfolio-button" href="{{ '/about/' | relative_url }}#cv">View CV</a>
    <a class="portfolio-text-link" href="{{ profile.scholar }}">Google Scholar</a>
  </div>
</section>

<div class="portfolio-columns">
  <section class="portfolio-column" id="work" aria-labelledby="selected-work-title">
    <h2 id="selected-work-title">Selected work</h2>
    <ul class="portfolio-rows">
      {% for work in site.data.selected_work %}
      <li>
        <h3>{{ work.title | escape }}</h3>
        <p>{{ work.preview_summary | escape }}</p>
        {% if work.id == 'mobile-antennas' %}
        <p><a class="portfolio-text-link" href="https://doi.org/10.1109/APMC65046.2025.11378996">APMC 2025 paper</a></p>
        {% endif %}
      </li>
      {% endfor %}
    </ul>
    <a class="portfolio-text-link" href="{{ '/about/' | relative_url }}">Engineering background</a>
  </section>
  <section class="portfolio-column" aria-labelledby="featured-notes-title">
    <h2 id="featured-notes-title">Engineering notes</h2>
    <ul class="portfolio-rows">
      {% for note in technical_notes limit: 2 %}
      {% assign series = site.data.series | where: "id", note.series | first %}
      <li>
        {% if series %}<p class="journal-kicker">{{ series.title | escape }}</p>{% endif %}
        <h3><a href="{{ note.url | relative_url }}">{% include display-note-title.html note=note series=series %}</a></h3>
        {% if note.summary %}<p>{{ note.summary | escape }}</p>{% endif %}
      </li>
      {% endfor %}
    </ul>
    <a class="portfolio-text-link" href="{{ '/notes/' | relative_url }}">Browse all notes</a>
  </section>
</div>

<section class="portfolio-about" aria-labelledby="home-about-title">
  <h2 id="home-about-title">About me</h2>
  <div>
    <p class="portfolio-about__credentials">Staff Engineer, Samsung Electronics · Ph.D.</p>
    <p>I started out designing compact mobile antennas, then worked on adaptive impedance tuning and RF hardware validation. My current work focuses on UWB receiver algorithms. I use link-level simulation and lab measurements to understand how RF impairments affect receiver performance.</p>
    <a class="portfolio-text-link" href="{{ '/about/' | relative_url }}">Full bio &amp; CV</a>
  </div>
</section>

{% if publications.size > 0 %}
<section class="portfolio-publications" id="publications">
  {% include publications.html items=publications %}
</section>
{% endif %}

{% assign patent_applications = site.data.patent_applications | where: "featured", true %}
{% if patent_applications.size > 0 %}
<section class="portfolio-publications portfolio-patents" id="patent-applications" aria-labelledby="patent-applications-title">
  <h2 id="patent-applications-title">Patent Applications</h2>
  <ol class="publication-list">
    {% for family in patent_applications %}
    {% include patent-record.html family=family %}
    {% endfor %}
  </ol>
  <p><a class="portfolio-text-link" href="{{ '/about/' | relative_url }}#patents">View patents and published applications</a></p>
</section>
{% endif %}
