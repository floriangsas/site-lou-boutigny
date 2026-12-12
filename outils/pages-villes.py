#!/usr/bin/env python3
"""Génère les pages « immobilier à <ville> » du site, le fichier assets/site.css et sitemap.xml.

Sources : index.html (styles, mentions légales) et assets/accueil.js (liste BIENS). À relancer après chaque modification
des biens ou des styles :  python3 outils/pages-villes.py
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

index = (ROOT / "index.html").read_text(encoding="utf-8")

# 1. Styles partagés, copiés depuis index.html
css = re.search(r"<style>(.*?)</style>", index, re.S).group(1)
(ROOT / "assets").mkdir(exist_ok=True)
(ROOT / "assets" / "site.css").write_text(css.strip() + "\n" + """
/* Pages villes */
.city-hero { padding-block: clamp(2.5rem, 6vw, 4.5rem) 2rem; }
.city-hero .lead { max-width: 62ch; }
.breadcrumb { font-size: .85rem; color: var(--muted); margin: 0 0 1rem; }
.breadcrumb a { color: inherit; }
.prose { max-width: 70ch; }
.prose h2 { margin-top: 0; }
.prose p { line-height: 1.7; }
.city-links { display: flex; flex-wrap: wrap; gap: .5rem; list-style: none; padding: 0; margin: 0; }
.city-links a { display: inline-block; padding: .4rem .9rem; border-radius: 999px; background: var(--wine-soft); color: var(--wine); font-weight: 500; text-decoration: none; }
.city-links a:hover { text-decoration: underline; }
.empty-city { padding: 1.25rem 1.5rem; border-radius: var(--radius); background: var(--stone); max-width: 60ch; }
.card-media img { width: 100%; height: 100%; object-fit: cover; }
.card h3 a { color: inherit; text-decoration: none; }
.card h3 a:hover { text-decoration: underline; }
.bien-detail { display: grid; grid-template-columns: 1.2fr 1fr; gap: 2rem; align-items: start; }
@media (max-width: 720px) { .bien-detail { grid-template-columns: 1fr; } }
""", encoding="utf-8")

# 2. Biens, lus dans index.html
accueil_js = (ROOT / "assets" / "accueil.js").read_text(encoding="utf-8")
biens_src = re.search(r"var BIENS = (\[.*?\n  \]);", accueil_js, re.S).group(1)
BIENS = json.loads(re.sub(r",\s*\]$", "]", biens_src.strip()))

def fmt(n):
    s = f"{n:,.1f}".rstrip("0").rstrip(".") if isinstance(n, float) and n % 1 else f"{int(n):,}"
    return s.replace(",", " ").replace(".", ",")

import unicodedata
def slugify(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")

DPE_COLORS = {"A": "#1a8f4a", "B": "#4fa83d", "C": "#a3c53a", "D": "#e3c22b", "E": "#e89a2c", "F": "#d9622b", "G": "#c0262d"}

def dpe_html(b):
    d = b.get("dpe", "")
    if d in DPE_COLORS:
        return f'<span class="dpe">DPE <b style="background:{DPE_COLORS[d]}">{d}</b></span>'
    if d:
        return f'<span class="dpe">DPE {html.escape(d)}</span>'
    return '<span class="dpe">' + ("DPE non requis" if b["type"] == "Terrain" else "DPE sur l&#39;annonce") + '</span>'

def titre_seo(t):
    """Google coupe les titres vers 60 caractères : on n'ajoute la marque que si elle tient."""
    return t + " | Lou Boutigny" if len(t) <= 46 else t

def coupe(t, n=155):
    """Coupe une description au dernier mot avant n caractères."""
    if len(t) <= n:
        return t
    return t[:n - 1].rsplit(" ", 1)[0].rstrip(" ,;:") + "…"

def fr(t):
    """Corrige les prépositions devant « Le Perchay » et « Vexin » dans les textes générés."""
    return t.replace("à Le Perchay", "au Perchay").replace("dans Vexin", "dans le Vexin").replace("Immobilier Le Perchay", "Immobilier au Perchay")

def ville_de(b):
    return re.sub(r"\s*\(.*\)", "", b["quartier"]).strip()

for b in BIENS:
    b["slug"] = slugify(f'{b["titre"]} {ville_de(b)} {b["ref"]}')

def card(b):
    e = html.escape
    badges = f'<span class="badge">{e(b["type"])}</span>' + (f'<span class="badge status">{e(b["statut"])}</span>' if b.get("statut") else "")
    if b["type"] == "Local commercial":
        specs = f'<div><dt>Surface de vente</dt><dd>{fmt(b["surface"])} m²</dd></div><div><dt>Prix / m²</dt><dd>{fmt(round(b["prix"] / b["surface"]))} €</dd></div><div><dt>Usage</dt><dd>Commerce</dd></div>'
    elif b["type"] == "Terrain":
        specs = f'<div><dt>Terrain</dt><dd>{fmt(b["surface"])} m²</dd></div><div><dt>Prix / m²</dt><dd>{fmt(round(b["prix"] / b["surface"]))} €</dd></div><div><dt>Statut</dt><dd>Constructible</dd></div>'
    else:
        specs = f'<div><dt>Surface</dt><dd>{fmt(b["surface"])} m²</dd></div><div><dt>Pièces</dt><dd>{b["pieces"]}</dd></div><div><dt>Chambres</dt><dd>{b["chambres"]}</dd></div>'
    media = f'<img src="{e(b["photo"])}" alt="{e(b["titre"])}, {e(b["quartier"])}" width="525" height="394" loading="lazy" referrerpolicy="no-referrer">' if b.get("photo") else ""
    voir = f'<a class="ref" href="{e(b["lien"])}" target="_blank" rel="noopener">Voir l\'annonce sur SeLoger</a>' if b.get("lien") else ""
    return (f'<article class="card"><div class="card-media">{media}<div class="badges">{badges}</div></div>'
            f'<div class="card-body"><div class="card-top"><div><h3><a href="/biens/{b["slug"]}/">{e(b["titre"])}</a></h3><div class="where">{e(b["quartier"])}</div></div>'
            f'<div class="price">{fmt(b["prix"])} €</div></div><dl class="specs">{specs}</dl><p class="desc">{e(b["desc"])}</p></div>'
            f'<div class="card-foot">{dpe_html(b)}{voir}'
            f'<a class="btn btn-wine" href="/#contact">Demander une visite</a></div></article>')

# 3. Pages : contenu écrit à la première personne, ton de Lou
PAGES = [
    {
        "slug": "immobilier-us", "ville": "Us", "cp": "95450", "match": ["Us ("],
        "title": "Immobilier à Us (95450) : maison à vendre, estimation",
        "desc": "J'habite à Us, dans le Vexin : estimation gratuite de votre maison, vente et achat à Us et dans les villages voisins. Réponse sous 24 h.",
        "h1": "Immobilier à Us : vendre ou acheter avec <em>votre voisine</em>",
        "lead": "J'habite à Us. Quand je vous parle du village, de ses rues, de ses maisons en pierre et de ce que recherchent les acheteurs qui veulent s'installer dans le Vexin, je vous parle de chez moi.",
        "body": [
            ("Vendre sa maison à Us", "Vendre à Us, ce n'est pas vendre en ville. Les acheteurs qui arrivent ici cherchent du calme, un jardin, une maison avec du caractère, souvent en quittant l'agglomération de Cergy-Pontoise ou Paris. Je sais mettre en avant ce qui compte pour eux : le cadre du Parc naturel régional du Vexin français, les volumes, l'extérieur, la vie de village."),
            ("Estimation gratuite de votre maison à Us", "Je viens chez vous, je prends le temps de visiter, de vous écouter, et je vous donne un prix argumenté à partir des ventes récentes du secteur. Pas un chiffre flatteur pour décrocher un mandat : le prix auquel votre maison peut vraiment se vendre."),
            ("Acheter à Us et autour", "Vous cherchez une maison à Us, à Ableiges ou dans un village voisin ? Dites-moi ce que vous voulez vraiment. Je connais les biens qui sortent, parfois avant qu'ils ne soient en ligne."),
        ],
        "voisins": ["immobilier-ableiges", "immobilier-le-perchay", "immobilier-santeuil", "immobilier-courcelles-sur-viosne", "immobilier-vexin", "immobilier-epiais-rhus"],
    },
    {
        "slug": "immobilier-ableiges", "ville": "Ableiges", "cp": "95450", "match": ["Ableiges"],
        "title": "Immobilier à Ableiges (95450) : estimation, vente",
        "desc": "Vendre ou acheter une maison à Ableiges, dans le Vexin français : estimation gratuite à domicile et accompagnement jusqu'au notaire. Réponse sous 24 h.",
        "h1": "Immobilier à Ableiges : <em>votre projet</em>, entre de bonnes mains",
        "lead": "Ableiges, c'est juste à côté de chez moi, à Us. C'est aussi là qu'est installée l'agence pour laquelle je travaille. Je connais le village, ses maisons et ses acheteurs.",
        "body": [
            ("Vendre à Ableiges", "Ableiges attire des familles qui veulent la campagne du Vexin sans s'éloigner de Pontoise. Pour bien vendre, il faut un prix cohérent avec les ventes du secteur et une présentation qui donne envie : de belles photos, une annonce honnête et des visites bien préparées."),
            ("Je m'occupe de tout", "Estimation, annonce, visites, négociation, suivi jusqu'au notaire : je reste votre seule interlocutrice. Après chaque visite, je vous appelle pour vous raconter comment ça s'est passé."),
            ("Vous cherchez à acheter ?", "Ableiges, Us et les villages autour ont peu de biens en vente à la fois. Laissez-moi votre recherche : je vous préviens dès qu'une maison qui vous correspond arrive."),
        ],
        "voisins": ["immobilier-us", "immobilier-vexin", "immobilier-pontoise", "immobilier-epiais-rhus"],
    },
    {
        "slug": "immobilier-vexin", "ville": "le Vexin", "cp": "95", "match": ["Us (", "Ableiges", "Épiais-Rhus"],
        "title": "Maison à vendre dans le Parc du Vexin français (95)",
        "desc": "Acheter ou vendre une maison dans le Parc du Vexin français : Us, Ableiges, Épiais-Rhus et villages voisins. Estimation gratuite, réponse sous 24 h.",
        "h1": "Immobilier dans le Vexin : <em>je vis ici</em>, je vends ici",
        "lead": "Longères, corps de ferme, maisons en pierre, terrains à bâtir : le Vexin a ses propres règles. J'y vis, à Us, et j'accompagne les vendeurs et les acheteurs de tout le secteur.",
        "body": [
            ("Un marché de villages", "Dans le Vexin, chaque village a son ambiance et son prix. Une maison au cœur d'un village ne se vend pas comme une maison en bordure de route, et une longère à rénover ne se vend pas comme une maison prête à habiter. Je vous aide à trouver le bon prix et les bons acheteurs."),
            ("Acheter une maison dans le Parc du Vexin français", "Beaucoup de communes font partie du Parc naturel régional du Vexin français. Pour les acheteurs, c'est un vrai atout. Pour un projet de travaux ou de construction, c'est aussi des règles à connaître : je vous oriente vers les bonnes personnes avant de signer."),
            ("Un agent immobilier qui vit dans le Vexin", "Vous cherchez un agent immobilier dans le Vexin ? Je suis commerciale en immobilier et j'habite à Us : je connais les prix, les villages et les acheteurs du secteur, et je fais moi-même chaque visite."),
            ("Les villages où j'interviens le plus", "Us, Ableiges, Épiais-Rhus et les villages voisins du Vexin français. Je me déplace aussi partout dans le Val-d'Oise : si votre commune n'est pas dans la liste, appelez-moi quand même."),
        ],
        "voisins": ["immobilier-us", "immobilier-ableiges", "immobilier-epiais-rhus", "immobilier-santeuil", "immobilier-le-perchay", "immobilier-courcelles-sur-viosne", "immobilier-marines"],
        "ailleurs": ["immobilier-pontoise", "immobilier-herblay-sur-seine", "immobilier-beaumont-sur-oise"],
    },
    {
        "slug": "immobilier-pontoise", "ville": "Pontoise", "cp": "95300", "match": ["Pontoise"],
        "title": "Immobilier à Pontoise (95300) : estimation, achat, vente",
        "desc": "Vendre ou acheter un appartement ou une maison à Pontoise : estimation gratuite à domicile, prix argumenté avec les ventes du quartier. Réponse sous 24 h.",
        "h1": "Immobilier à Pontoise : <em>vendre</em> au bon prix",
        "lead": "Pontoise, préfecture du Val-d'Oise, est à quelques minutes de chez moi. Centre historique, quartiers résidentiels, appartements proches des gares : chaque bien a son public.",
        "body": [
            ("Vendre un appartement ou une maison à Pontoise", "À Pontoise, les acheteurs comparent beaucoup : la proximité des transports, l'état de la copropriété, l'extérieur. Je vous aide à préparer votre bien et votre dossier pour que les visites se transforment en offres."),
            ("Estimation d'appartement ou de maison à Pontoise", "Je viens chez vous et je vous explique mon prix à partir des ventes récentes du quartier. Vous savez d'où vient le chiffre, et vous décidez en connaissance de cause."),
            ("Appartement ou maison à vendre à Pontoise", "Premier achat, investissement locatif ou maison familiale : dites-moi votre projet, je vous propose les biens qui y répondent vraiment."),
        ],
        "voisins": ["immobilier-vexin", "immobilier-us", "immobilier-ableiges", "immobilier-herblay-sur-seine"],
    },
    {
        "slug": "immobilier-epiais-rhus", "ville": "Épiais-Rhus", "cp": "95810", "match": ["Épiais-Rhus"],
        "title": "Maison et terrain à vendre à Épiais-Rhus (95810)",
        "desc": "Terrain à bâtir ou maison à Épiais-Rhus, village du Vexin français : vente, achat et estimation gratuite à domicile. Réponse sous 24 h.",
        "h1": "Immobilier à Épiais-Rhus : <em>la campagne</em> du Vexin",
        "lead": "Épiais-Rhus est un petit village du Vexin français, à quelques kilomètres de chez moi. Ici, les biens sont rares et chacun mérite d'être présenté avec soin.",
        "body": [
            ("Vendre un terrain ou une maison", "Un terrain à bâtir ne se vend pas comme une maison : il faut connaître les règles d'urbanisme, la viabilisation, ce que les acheteurs pourront construire. Je prépare ces réponses avant les visites pour rassurer les acheteurs."),
            ("Acheter dans un village du Vexin", "Vous rêvez de construire ou de vous installer au calme ? Je vous tiens au courant des terrains et maisons qui sortent à Épiais-Rhus et dans les villages voisins."),
        ],
        "voisins": ["immobilier-vexin", "immobilier-us", "immobilier-ableiges", "immobilier-pontoise"],
    },
    {
        "slug": "immobilier-herblay-sur-seine", "ville": "Herblay-sur-Seine", "cp": "95220", "match": ["Herblay"],
        "title": "Immobilier Herblay-sur-Seine (95220) : biens à vendre",
        "desc": "Appartements et maisons à vendre à Herblay-sur-Seine : centre-ville, La Plaine, la Tournade, les Bellevues. Estimation gratuite, réponse sous 24 h.",
        "h1": "Immobilier à Herblay-sur-Seine : <em>mes biens</em> et mon accompagnement",
        "lead": "Herblay-sur-Seine est l'une des villes où j'ai le plus de biens en vente : du studio en centre-ville à la maison avec jardin. Je connais bien ses quartiers et ce que cherchent les acheteurs.",
        "body": [
            ("Des quartiers très différents", "Centre-ville, La Plaine, la Tournade, les Bellevues : à Herblay, le prix dépend beaucoup du quartier, de l'étage, de l'extérieur. Je vous donne une estimation qui tient compte de tout ça."),
            ("Vendre son appartement ou sa maison à Herblay", "Annonce soignée, visites filtrées, compte rendu après chaque visite, accompagnement jusqu'à la signature chez le notaire : vous savez toujours où en est votre vente."),
        ],
        "voisins": ["immobilier-pontoise", "immobilier-vexin", "immobilier-beaumont-sur-oise", "immobilier-us"],
    },
    {
        "slug": "immobilier-beaumont-sur-oise", "ville": "Beaumont-sur-Oise", "cp": "95260", "match": ["Beaumont-sur-Oise"],
        "title": "Immobilier à Beaumont-sur-Oise : logements, commerces",
        "desc": "Vendre ou acheter à Beaumont-sur-Oise : maisons, appartements et locaux commerciaux en centre-ville. Estimation gratuite, réponse sous 24 h.",
        "h1": "Immobilier à Beaumont-sur-Oise : <em>logements</em> et commerces",
        "lead": "À Beaumont-sur-Oise, j'accompagne aussi bien les particuliers que les commerçants : maison, appartement ou local commercial en centre-ville.",
        "body": [
            ("Vendre un local commercial", "Un local se vend sur des critères précis : emplacement, passage, surface de vente, possibilités d'activité. Je prépare un dossier clair pour les acheteurs et les investisseurs."),
            ("Vendre ou acheter un logement", "Pour une maison ou un appartement, je vous propose une estimation gratuite chez vous, argumentée avec les ventes récentes du secteur."),
        ],
        "voisins": ["immobilier-herblay-sur-seine", "immobilier-pontoise", "immobilier-vexin"],
    },
    {
        "slug": "immobilier-val-de-marne", "ville": "le Val-de-Marne", "cp": "94", "match": ["(94", "Neuilly-sur-Marne"],
        "title": "Immobilier Nogent, Fontenay-sous-Bois, Vincennes (94)",
        "desc": "Vendre ou acheter à Nogent-sur-Marne, Fontenay-sous-Bois, Vincennes ou Neuilly-sur-Marne : estimation gratuite en bords de Marne. Réponse sous 24 h.",
        "h1": "Immobilier en bords de Marne : <em>je connais</em> le terrain",
        "lead": "J'ai fait trois ans d'alternance en location et gestion locative dans le Val-de-Marne, et j'y vends depuis deux ans et demi. Les bords de Marne n'ont plus de secret pour moi.",
        "body": [
            ("Nogent-sur-Marne, Fontenay-sous-Bois, Vincennes", "Des villes recherchées, avec des prix très différents d'une rue à l'autre. Studio près du bois, appartement familial, petit local : je vous aide à fixer le bon prix et à trouver le bon acheteur."),
            ("Investir ou acheter sa résidence principale", "Mon expérience en gestion locative m'aide à conseiller les investisseurs : loyer réaliste, charges, travaux à prévoir. Et pour une résidence principale, je vous fais visiter en vous disant les choses franchement."),
        ],
        "voisins": ["immobilier-vexin", "immobilier-us"],
    },

    # Villages du Vexin français autour d'Us (liste proposée, à confirmer par Lou)
    {
        "slug": "immobilier-santeuil", "ville": "Santeuil", "cp": "95640", "match": ["Santeuil"],
        "title": "Immobilier à Santeuil (95640) : estimation et vente",
        "desc": "Vendre ou acheter une maison à Santeuil, dans le Vexin français : estimation gratuite à domicile par votre voisine d'Us. Réponse sous 24 h.",
        "h1": "Immobilier à Santeuil : <em>une voisine</em> pour votre projet",
        "lead": "Santeuil est un village du Vexin français, juste à côté d'Us où j'habite. Je connais ses maisons, ses rues et ce que cherchent les familles qui veulent s'installer ici.",
        "body": [
            ("Vendre à Santeuil", "Dans un village comme Santeuil, il y a peu de biens en vente à la fois. Chaque maison doit être présentée avec soin et au bon prix dès le départ : un bien trop cher reste en ligne et finit par se vendre moins bien."),
            ("Une estimation sur place, gratuite", "Je viens chez vous, je visite, je vous écoute, et je vous donne un prix argumenté à partir des ventes récentes du Vexin. Vous savez d'où vient le chiffre."),
            ("Vous cherchez à acheter ?", "Laissez-moi votre recherche : je vous préviens dès qu'une maison à Santeuil ou dans un village voisin arrive, parfois avant qu'elle soit en ligne."),
        ],
        "voisins": ["immobilier-us", "immobilier-le-perchay", "immobilier-marines", "immobilier-vexin"],
    },
    {
        "slug": "immobilier-le-perchay", "ville": "Le Perchay", "cp": "95450", "match": ["Le Perchay", "Perchay"],
        "title": "Immobilier au Perchay (95450) : estimation et vente",
        "desc": "Vendre ou acheter une maison au Perchay, village du Vexin voisin d'Us : estimation gratuite à domicile, suivi jusqu'au notaire. Réponse sous 24 h.",
        "h1": "Immobilier au Perchay : <em>je connais</em> le village",
        "lead": "Le Perchay est l'un des villages voisins d'Us, où j'habite. Quand je vous parle du marché ici, je vous parle de mon coin.",
        "body": [
            ("Vendre au Perchay", "Les acheteurs qui regardent Le Perchay cherchent le calme du Vexin, un jardin et une maison avec du caractère. Je mets en avant ce qui compte pour eux et je prépare les visites pour qu'elles se transforment en offres."),
            ("Je m'occupe de tout", "Estimation, annonce, visites, négociation, suivi jusqu'au notaire : je reste votre seule interlocutrice, et je vous appelle après chaque visite."),
        ],
        "voisins": ["immobilier-us", "immobilier-santeuil", "immobilier-ableiges", "immobilier-vexin"],
    },
    {
        "slug": "immobilier-courcelles-sur-viosne", "ville": "Courcelles-sur-Viosne", "cp": "95650", "match": ["Courcelles-sur-Viosne"],
        "title": "Immobilier à Courcelles-sur-Viosne : estimation, vente",
        "desc": "Vendre ou acheter à Courcelles-sur-Viosne, dans la vallée de la Viosne : estimation gratuite à domicile, à deux pas d'Us. Réponse sous 24 h.",
        "h1": "Immobilier à Courcelles-sur-Viosne : <em>au calme</em>, près de tout",
        "lead": "Courcelles-sur-Viosne est dans la vallée de la Viosne, comme Us et Ableiges. Un village recherché par ceux qui veulent la campagne sans s'éloigner de Pontoise.",
        "body": [
            ("Vendre à Courcelles-sur-Viosne", "Ici, le prix dépend beaucoup de l'emplacement dans le village, de l'extérieur et de l'état de la maison. Je vous donne une estimation qui tient compte de tout ça, chiffres à l'appui."),
            ("Acheter dans la vallée de la Viosne", "Courcelles, Us, Ableiges : dites-moi ce que vous cherchez, je vous préviens dès qu'un bien qui vous correspond arrive."),
        ],
        "voisins": ["immobilier-us", "immobilier-ableiges", "immobilier-vexin", "immobilier-pontoise"],
    },
    {
        "slug": "immobilier-marines", "ville": "Marines", "cp": "95640", "match": ["Marines"],
        "title": "Immobilier à Marines (95640) : maisons, estimation",
        "desc": "Vendre ou acheter à Marines, bourg du Vexin français : maisons de village et appartements, estimation gratuite à domicile. Réponse sous 24 h.",
        "h1": "Immobilier à Marines : <em>le bourg</em> du Vexin",
        "lead": "Marines est le bourg commerçant du Vexin, à quelques kilomètres d'Us. On y trouve des maisons de village comme des appartements, et une vraie demande d'acheteurs.",
        "body": [
            ("Vendre à Marines", "Commerces, écoles, services : Marines attire des familles et des primo-accédants. Je vous aide à fixer le bon prix et à présenter votre bien pour ces acheteurs-là."),
            ("Une estimation gratuite et argumentée", "Je viens chez vous et je vous explique mon prix à partir des ventes récentes du secteur. Pas de chiffre flatteur pour décrocher un mandat."),
        ],
        "voisins": ["immobilier-santeuil", "immobilier-us", "immobilier-vexin", "immobilier-le-perchay"],
    },
]
BY_SLUG = {p["slug"]: p for p in PAGES}

def nom_court(p):
    return p["ville"].replace("le ", "").replace("Val-de-Marne", "Bords de Marne") if p["slug"] == "immobilier-val-de-marne" else p["ville"].replace("le ", "")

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

legal = re.search(r'(<details class="legal"[^>]*>.*?</details>)', index, re.S).group(1)

def page(p):
    e = html.escape
    url = f"{SITE}/{p['slug']}/"
    biens = [b for b in BIENS if any(m in b["quartier"] for m in p["match"])]
    court = nom_court(p)
    if biens:
        cards = '<div class="grid" style="margin-top:1.5rem">' + "".join(card(b) for b in biens) + "</div>"
    else:
        cards = (f'<p class="empty-city">Je n\'ai pas de bien en vente à {e(court)} en ce moment. '
                 f'<a href="/#contact">Laissez-moi votre recherche</a> : je vous préviens dès qu\'un bien qui vous correspond arrive. '
                 f'Vous pouvez aussi voir <a href="/#biens">tous mes biens du moment</a>.</p>')
    body = "".join(f"<h2>{e(t)}</h2><p>{e(x)}</p>" for t, x in p["body"])
    def lien(s):
        v = BY_SLUG[s]["ville"]
        label = "en bords de Marne" if s == "immobilier-val-de-marne" else ("dans " + v if v.startswith("le ") else "à " + v)
        return f'<li><a href="/{s}/">Immobilier {e(label)}</a></li>'
    voisins = "".join(lien(s) for s in p["voisins"])
    ailleurs = ""
    if p.get("ailleurs"):
        ailleurs = ('<h2 style="margin-top:2rem">Ailleurs dans le Val-d\'Oise</h2><ul class="city-links">'
                    + "".join(lien(s) for s in p["ailleurs"]) + "</ul>")
    ld = [
        {"@context": "https://schema.org", "@type": "RealEstateAgent", "name": "Lou Boutigny Immobilier",
         "url": SITE + "/", "image": SITE + "/images/lou-boutigny-portrait.jpg", "telephone": TEL_LINK, "email": EMAIL,
         "address": {"@type": "PostalAddress", "addressLocality": "Us", "postalCode": "95450", "addressRegion": "Île-de-France", "addressCountry": "FR"},
         "areaServed": {"@type": "City" if not p["ville"].startswith("le ") else "AdministrativeArea", "name": court}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": f"Immobilier {court}", "item": url}]},
    ]
    a_dans = "dans" if p["ville"].startswith("le ") else "à"
    titre_biens = {"immobilier-val-de-marne": "Mes biens à vendre en bords de Marne",
                   "immobilier-vexin": "Mes maisons et terrains à vendre dans le Vexin",
                   "immobilier-le-perchay": "Mes biens à vendre au Perchay"}.get(p["slug"], f"Mes biens à vendre {a_dans} {court}")
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(titre_seo(p['title']))}</title>
<meta name="description" content="{e(p['desc'])}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/images/logo/favicon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#6e1a2b">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="Lou Boutigny Immobilier">
<meta property="og:title" content="{e(titre_seo(p['title']))}">
<meta property="og:description" content="{e(p['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/images/lou-boutigny-terrain.jpg">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700&family=Instrument+Sans:wght@400;500;600&family=Caveat:wght@600&display=swap">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
{HEADER}

<main id="top">
  <section class="hero city-hero">
    <div class="wrap" style="display:block">
      <nav class="breadcrumb" aria-label="Fil d'Ariane"><a href="/">Accueil</a> › Immobilier {e(a_dans)} {e(court)}</nav>
      <p class="eyebrow">Lou Boutigny · commerciale en immobilier · {e(court)}{' (' + p['cp'] + ')' if len(p['cp']) == 5 else ''}</p>
      <h1>{p['h1']}</h1>
      <p class="lead">{e(p['lead'])}</p>
      <div class="hero-actions">
        <a class="btn btn-wine" href="/#estimation">Faire estimer mon bien gratuitement</a>
        <a class="btn btn-ghost" href="tel:{TEL_LINK}">Appelez-moi · {TEL}</a>
      </div>
    </div>
  </section>

  <section class="section" id="biens">
    <div class="wrap">
      <p class="eyebrow">À vendre</p>
      <h2>{e(titre_biens)}</h2>
      {cards}
    </div>
  </section>

  <section class="section">
    <div class="wrap"><div class="prose">
      {body}
      <p><a class="btn btn-wine" href="/#estimation">Demander mon estimation gratuite</a></p>
      <p style="color:var(--muted)">Réponse sous 24 h · je me déplace chez vous · un seul interlocuteur, du début à la fin.</p>
    </div></div>
  </section>

  <section class="section" style="padding-top:0">
    <div class="wrap">
      <h2>J'interviens aussi près de chez vous</h2>
      <ul class="city-links">{voisins}<li><a href="/">Tous mes biens et mon estimation</a></li></ul>
      {ailleurs}
    </div>
  </section>
</main>

<footer class="site-footer">
  <div class="wrap">
    <p><span class="hand footer-sign">Merci de votre visite !</span><br>© {datetime.date.today().year} Lou Boutigny Immobilier · <a href="tel:{TEL_LINK}">{TEL}</a> · <a class="insta-link" href="https://www.instagram.com/agenceacdi_genicourt/" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>Instagram de l'agence</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
    {legal}
  </div>
</footer>

<script src="/assets/menu.js" defer></script>
</body>
</html>
"""

for p in PAGES:
    d = ROOT / p["slug"]
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(fr(page(p)), encoding="utf-8")

# 4. Une page par bien
def page_ville_de(b):
    for p in PAGES:
        if p["slug"] in ("immobilier-vexin",):
            continue
        if any(m in b["quartier"] for m in p["match"]):
            return p
    return None

def bien_page(b):
    e = html.escape
    url = f"{SITE}/biens/{b['slug']}/"
    ville = ville_de(b)
    cp = re.search(r"\((\d{5})\)", b["quartier"]).group(1)
    pv = page_ville_de(b)
    title = f"{b['titre']} à vendre à {ville} · {fmt(b['prix'])} €"
    if len(title) > 65:
        title = f"{b['titre']} à vendre à {ville}"
    debut = f"{b['type']} à vendre à {ville} ({cp}), {fmt(b['prix'])} €. "
    fin = " Visite avec moi, réponse sous 24 h."
    desc = debut + b['desc'] + fin if len(debut + b['desc'] + fin) <= 155 else coupe(debut + b['desc'])
    ld = [
        {"@context": "https://schema.org", "@type": "RealEstateListing", "name": f"{b['titre']} à {ville}", "url": url,
         "description": b["desc"], "image": b.get("photo") or f"{SITE}/images/lou-boutigny-terrain.jpg",
         "offers": {"@type": "Offer", "price": b["prix"], "priceCurrency": "EUR", "availability": "https://schema.org/InStock"},
         "contentLocation": {"@type": "Place", "address": {"@type": "PostalAddress", "addressLocality": ville, "postalCode": cp, "addressCountry": "FR"}},
         "provider": {"@type": "RealEstateAgent", "name": "Lou Boutigny Immobilier", "url": SITE + "/", "telephone": TEL_LINK}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil", "item": SITE + "/"}]
            + ([{"@type": "ListItem", "position": 2, "name": f"Immobilier {nom_court(pv)}", "item": f"{SITE}/{pv['slug']}/"}] if pv else [])
            + [{"@type": "ListItem", "position": 3 if pv else 2, "name": b["titre"], "item": url}]},
    ]
    fil = '<a href="/">Accueil</a> › ' + (f'<a href="/{pv["slug"]}/">Immobilier {"en bords de Marne" if pv["slug"] == "immobilier-val-de-marne" else "à " + e(nom_court(pv))}</a> › ' if pv else "") + e(b["titre"])
    media = (f'<img src="{e(b["photo"])}" alt="{e(b["titre"])}, {e(b["quartier"])}" width="525" height="394" referrerpolicy="no-referrer" style="width:100%;height:auto;border-radius:var(--radius);aspect-ratio:4/3;object-fit:cover;background:var(--stone)">'
             if b.get("photo") else "")
    statut = f' · <strong>{e(b["statut"])}</strong>' if b.get("statut") else ""
    seloger = f'<a class="btn btn-ghost" href="{e(b["lien"])}" target="_blank" rel="noopener">Voir l\'annonce complète sur SeLoger</a>' if b.get("lien") else ""
    autres = [x for x in BIENS if x is not b and ville_de(x) == ville][:3]
    autres_html = ""
    if autres:
        autres_html = ('<section class="section" style="padding-top:0"><div class="wrap"><h2>Mes autres biens à ' + e(ville) + '</h2>'
                       '<div class="grid" style="margin-top:1.5rem">' + "".join(card(x) for x in autres) + '</div></div></section>')
    retour = f'<li><a href="/{pv["slug"]}/">Immobilier {"en bords de Marne" if pv["slug"] == "immobilier-val-de-marne" else "à " + e(nom_court(pv))}</a></li>' if pv else ""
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
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="Lou Boutigny Immobilier">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{e(b.get('photo') or SITE + '/images/lou-boutigny-terrain.jpg')}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700&family=Instrument+Sans:wght@400;500;600&family=Caveat:wght@600&display=swap">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
{HEADER}

<main id="top">
  <section class="hero city-hero">
    <div class="wrap" style="display:block">
      <nav class="breadcrumb" aria-label="Fil d'Ariane">{fil}</nav>
      <p class="eyebrow">{e(b['type'])} à vendre · {e(b['quartier'])}{statut}</p>
      <h1>{e(b['titre'])} à {e(ville)}</h1>
      <p class="lead" style="font-size:1.6rem;font-weight:700;color:var(--wine)">{fmt(b['prix'])} €</p>
    </div>
  </section>

  <section class="section">
    <div class="wrap bien-detail">
      <div>{media}</div>
      <div>
        <dl class="specs">{card(b).split('<dl class="specs">')[1].split('</dl>')[0]}</dl>
        <p style="line-height:1.7">{e(b['desc'])}</p>
        <p>{dpe_html(b)}</p>
        <p class="ref">{"DPE non requis pour un terrain." if b["type"] == "Terrain" else "Honoraires et descriptif complet sur l'annonce."} Réf. {e(b['ref'])}.</p>
        <div class="hero-actions">
          <a class="btn btn-wine" href="tel:{TEL_LINK}">Appelez-moi · {TEL}</a>
          <a class="btn btn-ghost" href="/#contact">Demander une visite</a>
          {seloger}
        </div>
        <p style="color:var(--muted);margin-top:1rem">Je vous réponds sous 24 h et je vous fais visiter moi-même.</p>
      </div>
    </div>
  </section>
  {autres_html}
  <section class="section" style="padding-top:0">
    <div class="wrap">
      <h2>Vous vendez aussi ?</h2>
      <p>Je viens estimer votre bien gratuitement, chez vous, et je vous donne un prix argumenté.</p>
      <ul class="city-links">{retour}<li><a href="/#biens">Tous mes biens à vendre</a></li><li><a href="/#estimation">Faire estimer mon bien</a></li></ul>
    </div>
  </section>
</main>

<footer class="site-footer">
  <div class="wrap">
    <p><span class="hand footer-sign">Merci de votre visite !</span><br>© {datetime.date.today().year} Lou Boutigny Immobilier · <a href="tel:{TEL_LINK}">{TEL}</a> · <a class="insta-link" href="https://www.instagram.com/agenceacdi_genicourt/" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>Instagram de l'agence</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
    {legal}
  </div>
</footer>

<script src="/assets/menu.js" defer></script>
</body>
</html>
"""

(ROOT / "biens").mkdir(exist_ok=True)
for b in BIENS:
    d = ROOT / "biens" / b["slug"]
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(fr(bien_page(b)), encoding="utf-8")

# 4 bis. Page 404 (servie automatiquement par Netlify pour toute adresse inconnue)
liens_404 = fr("".join(f'<li><a href="/{p["slug"]}/">Immobilier {"en bords de Marne" if p["slug"] == "immobilier-val-de-marne" else ("dans " + p["ville"] if p["ville"].startswith("le ") else "à " + p["ville"])}</a></li>' for p in PAGES))
(ROOT / "404.html").write_text(f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Page introuvable | Lou Boutigny</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#6e1a2b">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700&family=Instrument+Sans:wght@400;500;600&family=Caveat:wght@600&display=swap">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
{HEADER}

<main id="top">
  <section class="hero city-hero">
    <div class="wrap" style="display:block">
      <p class="eyebrow">Erreur 404</p>
      <h1>Oups, cette page <em>n'existe plus</em></h1>
      <p class="lead">Le bien que vous cherchiez est peut-être déjà vendu, ou le lien a changé. Pas de souci : voici de quoi retrouver votre chemin.</p>
      <div class="hero-actions">
        <a class="btn btn-wine" href="/#biens">Voir mes biens à vendre</a>
        <a class="btn btn-ghost" href="/#estimation">Faire estimer mon bien</a>
        <a class="btn btn-ghost" href="tel:{TEL_LINK}">Appelez-moi · {TEL}</a>
      </div>
    </div>
  </section>
  <section class="section" style="padding-top:0">
    <div class="wrap">
      <h2>Mes secteurs</h2>
      <ul class="city-links">{liens_404}<li><a href="/blog/">Mes conseils pour vendre</a></li></ul>
    </div>
  </section>
</main>

<footer class="site-footer">
  <div class="wrap">
    <p>© {datetime.date.today().year} Lou Boutigny Immobilier · <a href="tel:{TEL_LINK}">{TEL}</a></p>
  </div>
</footer>

<script src="/assets/menu.js" defer></script>
</body>
</html>
""", encoding="utf-8")

# 5. Sitemap
today = datetime.date.today().isoformat()
urls = ([(SITE + "/", "1.0")] + [(f"{SITE}/{p['slug']}/", "0.8") for p in PAGES]
        + [(f"{SITE}/biens/{b['slug']}/", "0.6") for b in BIENS]
        + [(f"{SITE}/{d.parent.relative_to(ROOT).as_posix()}/", "0.7") for d in sorted((ROOT / "blog").glob("**/index.html"))])  # blog : outils/blog.py
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod><priority>{pr}</priority></url>\n" for u, pr in urls)
    + "</urlset>\n", encoding="utf-8")
print(f"{len(PAGES)} pages villes et {len(BIENS)} pages biens générées.")
