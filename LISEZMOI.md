# Site Lou Boutigny — mise en ligne sur Netlify

Site statique (un seul fichier `index.html`), formulaires gérés par Netlify Forms.

## Mettre en ligne
1. Se connecter sur https://app.netlify.com (compte gratuit).
2. « Add new site » → « Deploy manually » → glisser-déposer ce dossier `site-lou-boutigny`.
3. Dans Site configuration → Forms : activer la détection des formulaires, puis redéployer.
4. Forms → Form notifications : ajouter une notification e-mail pour `estimation` et `contact`.

## Mettre à jour les biens
Dans `index.html`, modifier la liste `BIENS` (13 annonces relevées sur SeLoger le 2 décembre 2026, plus la maison d'Ableiges ajoutée le 11 décembre 2026).
Photos : chaque bien affiche la photo principale de son annonce SeLoger (lien direct). Si une photo ne charge plus (annonce retirée), une illustration s'affiche à la place.
Pour une photo à vous : la déposer dans `images/` et mettre `"photo": "images/nom.jpg"` sur le bien.
Photo d'accueil : `images/lou-boutigny-terrain.jpg` (photo Instagram de Lou, recadrée). Pour la changer, remplacer ce fichier en gardant le même nom (format portrait 4:5 conseillé). Petite photo ronde (signature, contact) : `images/lou-boutigny-portrait.jpg`.

## Logo
Dans `images/logo/` : logo bordeaux et blanc (SVG et PNG transparent), icône carrée et ronde (SVG et PNG 512 px).


## Mentions légales
Renseignées le 3 décembre 2026 (attestations CCI et RCP MMA). À mettre à jour quand elles expirent : attestation Srjac Gestion le 18/04/2027, RCP le 31/08/2027, attestation David Gestion le 10/10/2027.

## Nom de domaine
Domaine choisi : louboutigny-immo.fr (à acheter chez OVH). Dans Netlify : Domain management › Add a domain, puis recopier dans la zone DNS OVH les enregistrements indiqués par Netlify. Le site déclare déjà cette adresse (balise canonical, partage sur les réseaux, robots.txt et sitemap.xml).

## Pages villes (SEO local)

Les pages `immobilier-us/`, `immobilier-ableiges/`, `immobilier-vexin/`, `immobilier-pontoise/`, `immobilier-epiais-rhus/`, `immobilier-herblay-sur-seine/`, `immobilier-beaumont-sur-oise/` et `immobilier-val-de-marne/` sont générées, ainsi que `assets/site.css` et `sitemap.xml`, par :

    python3 outils/pages-villes.py

Relancez-le après chaque changement des biens (liste `BIENS` dans index.html) ou des styles. Les textes de chaque ville sont dans ce script.

## Scripts et badge Netlify
Aucun script ne doit être écrit directement dans les pages HTML : le JavaScript est dans `assets/accueil.js` (accueil, liste des biens) et `assets/menu.js` (pages villes). La règle de sécurité de `netlify.toml` n'autorise que ces fichiers, ce qui empêche aussi le badge « Powered by Netlify » de s'afficher par-dessus les boutons. Pour modifier les biens : `assets/accueil.js`, puis `python3 outils/pages-villes.py`.

## Pages biens et villages

`python3 outils/pages-villes.py` génère aussi une page par bien dans `biens/<titre-ville-ref>/` (même adresse que le lien des cartes de l'accueil, calculée dans `assets/accueil.js`) et les pages des villages du Vexin (Santeuil, Le Perchay, Courcelles-sur-Viosne, Marines). La FAQ de l'accueil est dans `index.html`, avec ses données pour Google (FAQPage) dans le `<head>` : modifier les deux ensemble.

## Blog (/blog/)

Les textes des articles sont dans `outils/blog-articles.md`. Après une modification, lancer `python3 outils/blog.py` : il régénère /blog/, les pages articles (avec FAQ et données structurées) et ajoute leurs adresses au sitemap.
