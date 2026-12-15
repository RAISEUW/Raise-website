#!/usr/bin/env python3
"""Build the RAISE-hosted project pages (project-<id>.html) for gallery tiles
that have no project page of their own, or that need more than their repo shows.

Page text lives here; header and footer are copied from talks.html so the pages
match the rest of the site. Run: python3 scripts/build_project_pages.py
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BACK = "index.html#projects"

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
        "partner": "Ruixin (Ray) Yang",
        "status": "Preliminary",
        "dek": "Do models know what they know? Early work on self-monitoring in LLMs.",
        "body": [
            "This project asks whether language models can monitor their own reasoning: whether they can tell when they are likely to be wrong, and whether they can use that signal to decide to answer, check their work or abstain.",
            "The work is preliminary. Results and code will appear here when they are ready.",
        ],
        "links": [],
        "image_alt": "Illustration: a reliability diagram comparing a model's confidence to its accuracy.",
    },
    "sidewalks": {
        "name": "TraversRL",
        "partner": "Bin Han, Navneeth Dhamotharan, Robert Wolfe, Bill Howe",
        "status": "ECCV 2026",
        "dek": "Mapping connected, routable sidewalk networks from aerial imagery, without hand-labeled training data.",
        "body": [
            "To plan a trip in a wheelchair or with a stroller, you need a sidewalk map that connects: crossings that join sidewalks, paths that continue past a tree or a parked truck. Most cities have no such map, and the usual approach of labeling sidewalk pixels in aerial images leaves broken fragments that cannot be routed. Hand-labeled training data for this task is also scarce.",
            "The model. TraversRL treats mapping as a sequence of decisions. A reinforcement learning agent starts on an aerial image and grows the pathway network step by step, as if walking it. Each step is a short or long move in a chosen direction, so the agent can follow complex layouts and bridge gaps where trees or shadows hide the path. Its reward combines a global term for how well the whole network connects with a local term for placing each segment precisely.",
            "Across three intersection datasets and three visual backbones, TraversRL beats a state-of-the-art segmentation baseline on buffered IoU and more than doubles its connectivity scores.",
            "The training data generator. PathwaySynth builds synthetic aerial scenes of streets and intersections in ordered steps: roads, corners, sidewalks and crosswalks, then buildings, driveways, trees, parked cars and lighting. The pathway network is derived from the same geometry that gets drawn, so every image comes with an exact ground truth and no one has to label anything.",
            "Dozens of readable settings control the scenes, such as intersection type, lane count, curb style and tree cover, and they are designed so a language model can set them from a one-line description. Planners and accessibility experts can describe what streets look like in their region and get matching training data. Researchers can vary one factor at a time, such as tree cover, to see where the model breaks. Above all, the generator can produce the rare, hard cases that real labeled data under-represents: odd intersection shapes, unfinished sidewalks and streets in places that have never been mapped. PathwaySynth is in active development, and its code will be released with the first results.",
        ],
        "links": [("Paper (arXiv)", "https://arxiv.org/abs/2607.17479"), ("Code (GitHub)", "https://github.com/BeanHam/2026-pathway-generation")],
        "image_alt": "TraversRL output: a generated pedestrian pathway network drawn over aerial imagery of an intersection.",
        "extra_figure": ("pathwaysynth.webp", "Three synthetic intersections made by PathwaySynth, each with its ground-truth pathway network drawn in green.", "Three intersections generated by PathwaySynth. Green: the ground-truth pathway network that comes with each image."),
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
    h = h[:start] + f'<meta name="description" content="{escape(p["dek"])}" />' + h[end:]
    h = h.replace('<link rel="stylesheet" href="assets/raise.css" />', '<link rel="stylesheet" href="assets/raise.css" />\n<link rel="stylesheet" href="assets/showcase.css" />')
    body = "\n".join(f"        <p>{escape(t)}</p>" for t in p["body"])
    extra = ""
    if p.get("extra_figure"):
        src, alt, cap = p["extra_figure"]
        extra = f'\n        <figure class="project-page__figure"><img src="assets/projects/{escape(src)}" alt="{escape(alt)}" /><figcaption>{escape(cap)}</figcaption></figure>'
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
{body}{extra}{links}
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
