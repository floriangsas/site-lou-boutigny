# Site Lou Boutigny — mise en ligne sur Netlify

Site statique (un seul fichier `index.html`), formulaires gérés par Netlify Forms.

## Mettre en ligne
1. Se connecter sur https://app.netlify.com (compte gratuit).
2. « Add new site » → « Deploy manually » → glisser-déposer ce dossier `site-lou-boutigny`.
3. Dans Site configuration → Forms : activer la détection des formulaires, puis redéployer.
4. Forms → Form notifications : ajouter une notification e-mail pour `estimation` et `contact`.

## Mettre à jour les biens
Dans `index.html`, modifier la liste `BIENS` (13 annonces relevées sur SeLoger le 2 décembre 2026).
Photos : chaque bien affiche la photo principale de son annonce SeLoger (lien direct). Si une photo ne charge plus (annonce retirée), une illustration s'affiche à la place.
Pour une photo à vous : la déposer dans `images/` et mettre `"photo": "images/nom.jpg"` sur le bien.
Photo d'accueil : `images/lou-boutigny-terrain.jpg` (photo Instagram de Lou, recadrée). Pour la changer, remplacer ce fichier en gardant le même nom (format portrait 4:5 conseillé). Petite photo ronde (signature, contact) : `images/lou-boutigny-portrait.jpg`.

## Logo
Dans `images/logo/` : logo bordeaux et blanc (SVG et PNG transparent), icône carrée et ronde (SVG et PNG 512 px).

## À compléter
- Mentions légales : carte professionnelle (T), SIRET, garant, assurance RCP
