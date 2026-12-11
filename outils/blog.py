#!/usr/bin/env python3
"""Génère le blog (/blog/ et une page par article) à partir de outils/blog-articles.md,
puis ajoute les adresses du blog au sitemap.

Usage : python3 outils/blog.py
"""
import datetime
import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://louboutigny-immo.fr"
TEL = "07 82 60 06 50"
TEL_LINK = "+33782600650"
EMAIL = "lou.boutigny.immo@gmail.com"
PUBLIE = "2026-12-06"
AUTEUR = {"@type": "Person", "name": "Lou Boutigny", "jobTitle": "Commerciale en immobilier", "url": SITE + "/#moi"}

index = (ROOT / "index.html").read_text(encoding="utf-8")
legal = re.search(r'(<details class="legal"[^>]*>.*?</details>)', index, re.S).group(1)

HEADER = """<header class="site-header">
  <div class="wrap">
    <a class="brand" href="/" aria-label="Lou Boutigny, accueil"><picture><source srcset="/images/logo/logo-lou-boutigny-blanc.svg" media="(prefers-color-scheme: dark)"><img src="/images/logo/logo-lou-boutigny-bordeaux.svg" alt="Lou Boutigny, Conseil immobilier" width="132" height="56"></picture></a>
    <div class="head-actions">
      <a class="icon-btn" href="tel:+33782600650" aria-label="Appelez-moi au 07 82 60 06 50"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg></a>
      <button class="icon-btn menu-toggle" type="button" aria-expanded="false" aria-controls="menu" aria-label="Ouvrir le menu"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path class="l1" d="M4 7h16"/><path class="l2" d="M4 12h16"/><path class="l3" d="M4 17h16"/></svg></button>
    </div>
    <nav class="nav" id="menu" aria-label="Navigation principale">
      <a href="/#moi">Qui suis-je</a>
      <a href="/#biens">Mes biens</a>
      <a href="/blog/">Conseils</a>
      <a href="/#estimation" class="m-only">Estimation gratuite</a>
      <a href="/#contact">Contact</a>
      <a class="btn btn-wine" href="/#estimation">Estimer mon bien</a>
    </nav>
  </div>
</header>"""


def inline(t):
    """Markdown en ligne : échappement, **gras**, [lien](url)."""
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', t)
    return t


def texte(t):
    """Texte brut (pour les données structurées)."""
    t = re.sub(r"\*\*(.+?)\*\*", r"\1", t)
    return re.sub(r"\[(.+?)\]\((.+?)\)", r"\1", t)


def lire_articles():
    src = (ROOT / "outils" / "blog-articles.md").read_text(encoding="utf-8")
    src = re.sub(r"<!--.*?-->", "", src, flags=re.S)
    articles = []
    for bloc in re.split(r"\n---\n", src):
        bloc = bloc.strip()
        if not bloc:
            continue
        a = {
            "url": re.search(r"- Adresse : (\S+)", bloc).group(1),
            "title": re.search(r"- Titre Google : (.+)", bloc).group(1).strip(),
            "desc": re.search(r"- Description Google : (.+)", bloc).group(1).strip(),
            "court": re.search(r"^## Article \d+ : (.+)$", bloc, re.M).group(1).strip(),
            "h1": re.search(r"^# (.+)$", bloc, re.M).group(1).strip(),
        }
        corps = bloc[bloc.index("\n# ") + 1:].split("\n", 1)[1].strip()
        # Dernières lignes : appel à l'action en gras + ligne de liens
        lignes = corps.split("\n")
        liens = lignes.pop().strip()
        while not lignes[-1].strip():
            lignes.pop()
        cta = lignes.pop().strip()
        corps = "\n".join(lignes)
        a["cta"], a["cta_liens"] = cta, liens
        # FAQ
        faq = []
        if "### Questions fréquentes" in corps:
            corps, faq_src = corps.split("### Questions fréquentes", 1)
            for q, r in re.findall(r"\*\*(.+?)\*\*\n(.+)", faq_src):
                faq.append((q.strip(), r.strip()))
        a["faq"] = faq
        a["corps"] = corps.strip()
        a["slug"] = a["url"].strip("/").split("/")[-1]
        articles.append(a)
    return articles


def md_vers_html(md):
    out, liste = [], []

    def fin_liste():
        if liste:
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in liste) + "</ul>")
            liste.clear()

    for para in re.split(r"\n\s*\n", md):
        for ligne in para.split("\n"):
            ligne = ligne.rstrip()
            if ligne.startswith("- "):
                liste.append(ligne[2:])
                continue
            fin_liste()
            if not ligne:
                continue
            if ligne.startswith("### "):
                out.append(f"<h2>{inline(ligne[4:])}</h2>")
            elif re.fullmatch(r"\*\*[^*]+\*\*", ligne):
                out.append(f"<h3>{inline(ligne[2:-2])}</h3>")
            else:
                out.append(f"<p>{inline(ligne)}</p>")
        fin_liste()
    return "\n      ".join(out)


def cta_html(a):
    boutons = []
    for t, u in re.findall(r"\[(.+?)\]\((.+?)\)", a["cta_liens"]):
        cls = "btn-wine" if "estimation" in u else "btn-ghost"
        boutons.append(f'<a class="btn {cls}" href="{u}">{html.escape(t)}</a>')
    return f"""<div class="blog-cta">
        <p>{inline(a['cta'].strip('*'))}</p>
        <div class="hero-actions">{''.join(boutons)}<a class="btn btn-ghost" href="tel:{TEL_LINK}">Appelez-moi · {TEL}</a></div>
      </div>"""


def faq_html(faq):
    if not faq:
        return ""
    items = "".join(
        f'<details class="faq-item"><summary>{inline(q)}</summary><p>{inline(r)}</p></details>' for q, r in faq)
    return f"""<h2>Questions fréquentes</h2>
      <div class="faq-list">{items}</div>"""


def head(title, desc, url, ld, og_type="article"):
    e = html.escape
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/images/logo/favicon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#6e1a2b">
<meta name="author" content="Lou Boutigny">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="Lou Boutigny Immobilier">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/images/lou-boutigny-terrain.jpg">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700&family=Instrument+Sans:wght@400;500;600&family=Caveat:wght@600&display=swap">
<link rel="stylesheet" href="/assets/site.css">
<link rel="stylesheet" href="/assets/blog.css">
</head>
<body>
{HEADER}
"""


def foot():
    return f"""
<footer class="site-footer">
  <div class="wrap">
    <p><span class="hand footer-sign">Merci de votre visite !</span><br>© {datetime.date.today().year} Lou Boutigny Immobilier · <a href="tel:{TEL_LINK}">{TEL}</a> · <a class="insta-link" href="https://www.instagram.com/agenceacdi_genicourt/" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>Instagram de l'agence</a> · <a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="/blog/">Conseils immobiliers</a></p>
    {legal}
  </div>
</footer>

<script src="/assets/menu.js" defer></script>
</body>
</html>
"""


def fil(*etapes):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": u} for i, (n, u) in enumerate(etapes, 1)]}


def page_article(a, articles):
    e = html.escape
    url = SITE + a["url"]
    ld = [
        {"@context": "https://schema.org", "@type": "BlogPosting", "headline": a["h1"], "description": a["desc"],
         "url": url, "mainEntityOfPage": url, "inLanguage": "fr-FR", "datePublished": PUBLIE, "dateModified": PUBLIE,
         "image": SITE + "/images/lou-boutigny-terrain.jpg", "author": AUTEUR,
         "publisher": {"@type": "Organization", "name": "Lou Boutigny Immobilier", "url": SITE + "/",
                       "logo": {"@type": "ImageObject", "url": SITE + "/images/logo/logo-lou-boutigny-bordeaux.png"}}},
        fil(("Accueil", SITE + "/"), ("Conseils", SITE + "/blog/"), (a["court"], url)),
    ]
    if a["faq"]:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": texte(q), "acceptedAnswer": {"@type": "Answer", "text": texte(r)}}
            for q, r in a["faq"]]})
    autres = "".join(f'<li><a href="{b["url"]}">{e(b["h1"])}</a></li>' for b in articles if b is not a)
    return head(a["title"], a["desc"], url, ld) + f"""
<main id="top">
  <article>
    <section class="hero city-hero">
      <div class="wrap" style="display:block">
        <nav class="breadcrumb" aria-label="Fil d'Ariane"><a href="/">Accueil</a> › <a href="/blog/">Conseils</a> › {e(a['court'])}</nav>
        <p class="eyebrow">Conseils de Lou · <time datetime="{PUBLIE}">6 décembre 2026</time></p>
        <h1>{inline(a['h1'])}</h1>
      </div>
    </section>

    <section class="section">
      <div class="wrap"><div class="prose blog-prose">
      {md_vers_html(a['corps'])}
      {faq_html(a['faq'])}
      {cta_html(a)}
      </div></div>
    </section>
  </article>

  <section class="section" style="padding-top:0">
    <div class="wrap">
      <h2>À lire aussi</h2>
      <ul class="city-links blog-links">{autres}<li><a href="/blog/">Tous mes conseils</a></li></ul>
      <h2 style="margin-top:2rem">J'interviens près de chez vous</h2>
      <ul class="city-links"><li><a href="/immobilier-vexin/">Immobilier dans le Vexin</a></li><li><a href="/immobilier-us/">Immobilier à Us</a></li><li><a href="/immobilier-val-de-marne/">Immobilier en Val-de-Marne</a></li><li><a href="/">Tous mes biens</a></li></ul>
    </div>
  </section>
</main>
""" + foot()


def page_index(articles):
    e = html.escape
    url = SITE + "/blog/"
    title = "Conseils pour bien vendre son bien immobilier | Lou Boutigny"
    desc = ("Diagnostics, métrage, ménage, rangement, jardin : mes conseils pour préparer la vente de votre maison "
            "ou appartement dans le Vexin et le Val-de-Marne.")
    ld = [
        {"@context": "https://schema.org", "@type": "Blog", "name": "Les conseils de Lou", "url": url,
         "inLanguage": "fr-FR", "author": AUTEUR,
         "blogPost": [{"@type": "BlogPosting", "headline": a["h1"], "url": SITE + a["url"], "datePublished": PUBLIE}
                      for a in articles]},
        fil(("Accueil", SITE + "/"), ("Conseils", url)),
    ]
    cartes = "".join(f"""
        <a class="blog-card" href="{a['url']}">
          <span class="eyebrow">{e(a['court'])}</span>
          <h2>{e(a['h1'])}</h2>
          <p>{e(a['desc'])}</p>
          <span class="blog-more">Lire l'article →</span>
        </a>""" for a in articles)
    return head(title, desc, url, ld, og_type="website") + f"""
<main id="top">
  <section class="hero city-hero">
    <div class="wrap" style="display:block">
      <nav class="breadcrumb" aria-label="Fil d'Ariane"><a href="/">Accueil</a> › Conseils</nav>
      <p class="eyebrow">Les conseils de Lou</p>
      <h1>Bien préparer la vente de <em>votre bien</em></h1>
      <p class="lead">Ce que j'explique à chaque propriétaire avant une mise en vente : les diagnostics, le métrage, le ménage, le rangement, le jardin. Des conseils simples, pour vendre au bon prix et sereinement.</p>
      <div class="hero-actions">
        <a class="btn btn-wine" href="/#estimation">Faire estimer mon bien gratuitement</a>
        <a class="btn btn-ghost" href="tel:{TEL_LINK}">Appelez-moi · {TEL}</a>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="blog-grid">{cartes}
      </div>
    </div>
  </section>
</main>
""" + foot()


def maj_sitemap(articles):
    chemin = ROOT / "sitemap.xml"
    s = chemin.read_text(encoding="utf-8")
    s = re.sub(r"  <url><loc>[^<]*/blog/[^<]*</loc>.*?</url>\n", "", s)
    ajout = f"  <url><loc>{SITE}/blog/</loc><lastmod>{PUBLIE}</lastmod><priority>0.7</priority></url>\n" + "".join(
        f"  <url><loc>{SITE}{a['url']}</loc><lastmod>{PUBLIE}</lastmod><priority>0.7</priority></url>\n"
        for a in articles)
    chemin.write_text(s.replace("</urlset>", ajout + "</urlset>"), encoding="utf-8")


if __name__ == "__main__":
    articles = lire_articles()
    (ROOT / "blog").mkdir(exist_ok=True)
    (ROOT / "blog" / "index.html").write_text(page_index(articles), encoding="utf-8")
    for a in articles:
        d = ROOT / a["url"].strip("/")
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(page_article(a, articles), encoding="utf-8")
    maj_sitemap(articles)
    print(f"{len(articles)} articles générés dans /blog/.")
