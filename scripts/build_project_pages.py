#!/usr/bin/env python3
"""Build the RAISE-hosted project pages (project-<id>.html) for gallery tiles
that have no GitHub repo or project page of their own.

Page text lives here; header and footer are copied from talks.html so the pages
match the rest of the site. Run: python3 scripts/build_project_pages.py
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BACK = "preview-gallery.html#projects"  # TODO before launch: point at the homepage gallery

PAGES = {
    "kuow": {
        "name": "AI Governance at KUOW",
        "partner": "KUOW Public Radio",
        "status": "Active",
        "dek": "Helping a public newsroom set policy for responsible use of AI.",
        "body": [
            "RAISE is working with KUOW, the NPR member station licensed to the University of Washington, on how a public newsroom should govern its use of AI: where AI tools can help reporting and production, where they should not be used, and how to keep the station's standards for accuracy and public trust.",
            "This page will grow as the work produces public results.",
        ],
        "links": [],
        "image_alt": "Illustration: a broadcast waveform with two highlighted segments.",
    },
    "iceout": {
        "name": "ICEOUT.org trend analysis",
        "partner": "ICEOUT.org",
        "status": "Planned",
        "dek": "Looking for trends in community reports of immigration enforcement.",
        "body": [
            "ICEOUT.org (People Over Papers) is a community-run map where people report immigration enforcement activity as they see it. We plan to analyze trends in these public reports: how activity changes over time and from place to place, and what the reports can and cannot tell us.",
            "Crowdsourced reports have real limits. They reflect who is reporting and where, not only what is happening, and many reports are unverified. Our analysis will account for that bias, and it will protect the privacy and safety of the people who report and the people in the reports.",
            "This work has not started yet. Results will be posted here.",
        ],
        "links": [("ICEOUT.org", "https://iceout.org/")],
        "image_alt": "Illustration: clusters of dots on a schematic street grid. The points are random, not real reports.",
    },
    "epistemic-alignment": {
        "name": "Epistemic Alignment",
        "partner": "Nicholas Clark, Hua Shen, Bill Howe, Tanushree Mitra",
        "status": "COLM 2025",
        "dek": "A framework for how LLMs should deliver knowledge to match what users actually need.",
        "body": [
            "People ask LLMs for knowledge with different needs: how much to trust an answer, how much detail they want, and which viewpoints to hear. LLMs mostly answer everyone the same way. Epistemic Alignment draws on the philosophy of knowledge to name this gap.",
            "The framework sets out ten challenges in how knowledge is delivered, grouped under epistemic responsibility, epistemic personalization and testimonial reliability. It then checks how far today's LLM platforms let users state these needs.",
        ],
        "links": [("Paper (OpenReview)", "https://openreview.net/pdf?id=Orvjm9UqH2"), ("arXiv", "https://arxiv.org/abs/2504.01205")],
        "image_alt": "Figure 1 of the paper: the epistemic challenges grouped under responsibility, personalization and testimonial reliability.",
    },
    "metacognition": {
        "name": "Metacognition",
        "partner": "Ray",
        "status": "Preliminary",
        "dek": "Do models know what they know? Early work on self-monitoring in LLMs.",
        "body": [
            "This project asks whether language models can monitor their own reasoning: whether they can tell when they are likely to be wrong, and whether they can use that signal to decide to answer, check their work or abstain.",
            "The work is preliminary. Results and code will appear here when they are ready.",
        ],
        "links": [],
        "image_alt": "Illustration: a reliability diagram comparing a model's confidence to its accuracy.",
    },
}


def split_template():
    src = (ROOT / "talks.html").read_text(encoding="utf-8")
    head, rest = src.split("<main id=\"main-content\">", 1)
    _, foot = rest.split("</main>", 1)
    head = head.replace(' aria-current="page"', "")
    return head, foot


def page(pid, p, head, foot):
    title = f"{escape(p['name'])} · RAISE — University of Washington"
    h = head.replace(head[head.index("<title>"):head.index("</title>") + 8], f"<title>{title}</title>")
    start = h.index('<meta name="description"')
    end = h.index(">", start) + 1
    h = h[:start] + f'<meta name="description" content="{escape(p["dek"])}" />\n<meta name="robots" content="noindex" />' + h[end:]
    h = h.replace('<link rel="stylesheet" href="assets/raise.css" />', '<link rel="stylesheet" href="assets/raise.css" />\n<link rel="stylesheet" href="assets/showcase.css" />')
    body = "\n".join(f"        <p>{escape(t)}</p>" for t in p["body"])
    links = ""
    if p["links"]:
        items = "".join(f'<li><a href="{escape(u)}" target="_blank" rel="noopener">{escape(l)} <span class="arr">↗</span></a></li>' for l, u in p["links"])
        links = f'\n        <ul class="project-page__links">{items}</ul>'
    main = f"""<main id="main-content">
  <div class="page-hero">
    <div class="wrap">
      <span class="eyebrow">Project · {escape(p['status'])}</span>
      <h1>{escape(p['name'])}</h1>
      <p class="dek">{escape(p['dek'])}</p>
    </div>
  </div>

  <section class="section--tight">
    <div class="wrap project-page">
      <figure class="project-page__figure"><img src="assets/projects/{pid}.webp" alt="{escape(p['image_alt'])}" /></figure>
      <div class="project-page__text">
        <p class="project-page__people">{escape(p['partner'])}</p>
{body}{links}
        <p><a href="{BACK}">← All projects</a></p>
      </div>
    </div>
  </section>
</main>"""
    return h + main + foot


def main():
    head, foot = split_template()
    for pid, p in PAGES.items():
        (ROOT / f"project-{pid}.html").write_text(page(pid, p, head, foot), encoding="utf-8")
        print(f"wrote project-{pid}.html")


if __name__ == "__main__":
    main()
