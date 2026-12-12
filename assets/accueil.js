// Accueil : liste des biens, formulaires, menu et barre du bas.
// Les biens (var BIENS) sont aussi lus par outils/pages-villes.py.
(function () {
  // Biens d'exemple : à remplacer par les vrais mandats (photo = chemin vers images/xxx.jpg une fois en ligne)
  // Biens confiés à Lou (source : pages SeLoger de SRJAC Gestion et AGEVEDIM, 2 décembre 2026). Photos : photo principale de chaque annonce SeLoger.. Pour ajouter une photo : photo: "images/nom.jpg"
  var BIENS = [
    {"ref": "LB-01", "type": "Appartement", "titre": "T3 au dernier étage", "quartier": "Herblay-sur-Seine (95220)", "prix": 241000, "surface": 61.6, "pieces": 3, "chambres": 2, "dpe": "C", "statut": "", "desc": "3 pièces au 4e et dernier étage, quartier La Plaine.", "scene": "immeuble", "lien": "https://www.seloger.com/annonce/achat/ile-de-france/val-d-oise-95/herblay-sur-seine-95220/25L8GU169SW2", "photo": "https://cdnihddipa.cloudimg.io/1/d/6/a/1d6a24da-34b4-4538-8108-a8fd2a493a50.jpg?ci_seal=401ea6273fb13738b4b10c9e353bf7286c7b25b2&w=525&h=394"},
    {"ref": "LB-02", "type": "Appartement", "titre": "T3 en rez-de-chaussée", "quartier": "Herblay-sur-Seine (95220)", "prix": 217000, "surface": 74, "pieces": 3, "chambres": 2, "dpe": "E", "statut": "", "desc": "74 m² en rez-de-chaussée d'une petite résidence, centre-ville.", "scene": "immeuble", "lien": "https://www.seloger.com/annonce/achat/ile-de-france/val-d-oise-95/herblay-sur-seine-95220/26HWE89K67DV", "photo": "https://cdnihddipa.cloudimg.io/c/f/4/1/cf410260-b524-4d1c-817b-afe824e7e015.png?ci_seal=7e5af56772fbbfe6de445e54ac6536e3e0277a4e&w=525&h=394"},
    {"ref": "LB-03", "type": "Appartement", "titre": "Duplex 4 pièces", "quartier": "Herblay-sur-Seine (95220)", "prix": 255000, "surface": 92.6, "pieces": 4, "chambres": 3, "dpe": "D", "statut": "Nouveau", "desc": "Duplex de 92,6 m² avec 3 chambres, quartier de la Tournade.", "scene": "immeuble", "lien": "https://www.seloger.com/annonce/achat/ile-de-france/val-d-oise-95/herblay-sur-seine-95220/26G7W8992IRQ", "photo": "https://cdnihddipa.cloudimg.io/b/d/f/6/bdf6ce27-0cba-4d3c-96a6-76bcd81e7d7c.jpg?ci_seal=d03ce53f1483bdb5c076ba677839086e3fc40e95&w=525&h=394"},
    {"ref": "LB-04", "type": "Appartement", "titre": "Duplex 2 pièces", "quartier": "Herblay-sur-Seine (95220)", "prix": 130000, "surface": 29.5, "pieces": 2, "chambres": 1, "dpe": "D", "statut": "", "desc": "Duplex au 1er étage, centre-ville.", "scene": "immeuble", "lien": "https://www.seloger.com/annonce/achat/ile-de-france/val-d-oise-95/herblay-sur-seine-95220/26FW35HG5MZP", "photo": "https://cdnihddipa.cloudimg.io/f/e/8/c/fe8c7a3f-10d0-450c-bac9-bb4b1dd9ee28.png?ci_seal=426bcceb5c59ff36060a90f84b8e1a9838b1a863&w=525&h=394"},
    {"ref": "LB-05", "type": "Appartement", "titre": "2 pièces en centre-ville", "quartier": "Herblay-sur-Seine (95220)", "prix": 179000, "surface": 48.2, "pieces": 2, "chambres": 1, "dpe": "D", "statut": "", "desc": "2 pièces de 48,2 m² en rez-de-chaussée, au cœur d'Herblay.", "scene": "immeuble", "lien": "https://www.seloger.com/annonce/achat/ile-de-france/val-d-oise-95/herblay-sur-seine-95220/26AJ2T9XVM7A", "photo": "https://cdnihddipa.cloudimg.io/b/c/9/8/bc9896dc-06a4-4e7d-8cf1-cb92ee34faf9.jpg?ci_seal=10de5677fc33a080da72dece2e7f3e3ed10835e1&w=525&h=394"},
    {"ref": "LB-06", "type": "Maison", "titre": "Maison 6 pièces avec jardin", "quartier": "Herblay-sur-Seine (95220)", "prix": 289000, "surface": 97, "pieces": 6, "chambres": 3, "dpe": "D", "statut": "Sous offre", "desc": "97 m² habitables sur 170 m² de terrain, quartier Les Bellevues.", "scene": "meuliere", "lien": "https://www.seloger.com/annonce/achat/ile-de-france/val-d-oise-95/herblay-sur-seine-95220/264HBB2NQYLU", "photo": "https://cdnihddipa.cloudimg.io/2/b/9/e/2b9e2f78-9e37-4483-ada3-7b1a5d2171e8.png?ci_seal=7bf275b90c121d9d463a09a53e43312a16eaf289&w=525&h=394"},
    {"ref": "LB-07", "type": "Appartement", "titre": "2 pièces à l'Hermitage", "quartier": "Pontoise (95300)", "prix": 165000, "surface": 44, "pieces": 2, "chambres": 1, "dpe": "D", "statut": "", "desc": "44 m² au 1er étage, quartier de l'Hermitage.", "scene": "immeuble", "lien": "https://www.seloger.com/annonce/achat/ile-de-france/val-d-oise-95/pontoise-95300/26D6BGA6NMY5", "photo": "https://cdnihddipa.cloudimg.io/0/f/0/6/0f06e48d-80c7-42bf-a50f-a89d582af96a.jpg?ci_seal=95980bb86a2703fcb2dfff81efe90fbc0a402bd9&w=525&h=394"},
    {"ref": "LB-08", "type": "Terrain", "titre": "Terrain constructible de 726 m²", "quartier": "Épiais-Rhus (95810)", "prix": 148000, "surface": 726, "pieces": 0, "chambres": 0, "dpe": "", "statut": "", "desc": "Terrain à bâtir de 726 m² dans un village du Vexin français.", "scene": "terrain", "lien": "https://www.seloger.com/annonce/achat/ile-de-france/val-d-oise-95/epiais-rhus-95810/26S35Q4AIV4D", "photo": "https://cdnihddipa.cloudimg.io/0/3/e/b/03eba43e-cd00-4be9-9f6b-592f2345f2dd.jpg?ci_seal=2c15341bc6998ad4f0340f4f0c6805a3151392ad&w=525&h=394"},
    {"ref": "LB-09", "type": "Local commercial", "titre": "Local commercial de 169 m²", "quartier": "Beaumont-sur-Oise (95260)", "prix": 340000, "surface": 169.3, "pieces": 0, "chambres": 0, "dpe": "en cours", "statut": "", "desc": "169,3 m² de surface de vente en centre-ville.", "scene": "commerce", "lien": "https://www.seloger.com/260194879/detail.htm", "photo": "https://cdnihddipa.cloudimg.io/2/4/a/6/24a6a8e8-960d-4c36-8628-84e69d8dd662.jpg?ci_seal=1106585895043315913d574db9517f1fb48b1d37&w=525&h=394"},
    {"ref": "LB-10", "type": "Appartement", "titre": "Studio au rez-de-chaussée", "quartier": "Fontenay-sous-Bois (94120)", "prix": 160000, "surface": 26.6, "pieces": 1, "chambres": 0, "dpe": "G", "statut": "", "desc": "Studio de 26,6 m² dans le quartier du Village.", "scene": "immeuble", "lien": "https://www.seloger.com/annonce/achat/ile-de-france/val-de-marne-94/fontenay-sous-bois-94120/26SF7LUIYFIK", "photo": "https://cdnihddipa.cloudimg.io/b/1/f/0/b1f08acb-9499-46a0-b74e-c3e92800e1d2.jpg?ci_seal=0c698c23ec49eea7a41541f28d7008d8be9a40de&w=525&h=394"},
    {"ref": "LB-11", "type": "Appartement", "titre": "2 pièces au Village", "quartier": "Fontenay-sous-Bois (94120)", "prix": 169600, "surface": 28.1, "pieces": 2, "chambres": 1, "dpe": "G", "statut": "Sous offre", "desc": "2 pièces de 28,1 m² en rez-de-chaussée, quartier du Village.", "scene": "immeuble", "lien": "https://www.seloger.com/annonce/achat/ile-de-france/val-de-marne-94/fontenay-sous-bois-94120/26NWRWP89EMT", "photo": "https://cdnihddipa.cloudimg.io/a/6/f/0/a6f09893-33cb-4d54-b3bf-b971210e90e0.png?ci_seal=3cfbc2d3a67685c0feffd0f27f7ea2972e0d0b33&w=525&h=394"},
    {"ref": "LB-12", "type": "Appartement", "titre": "Studio proche du Bois", "quartier": "Vincennes (94300)", "prix": 96600, "surface": 21.2, "pieces": 1, "chambres": 0, "dpe": "non soumis", "statut": "", "desc": "Studio de 21,2 m², quartier Diderot-Domaine du Bois.", "scene": "immeuble", "lien": "https://www.seloger.com/annonce/achat/ile-de-france/val-de-marne-94/vincennes-94300/26HX6MURJHHP", "photo": "https://cdnihddipa.cloudimg.io/4/3/4/a/434af621-aa7e-4ea5-824d-2e3a287ea3a6.jpg?ci_seal=fe22c29686cc7c600a3450a7df7fe42a09ec7d59&w=525&h=394"},
    {"ref": "LB-13", "type": "Local commercial", "titre": "Local commercial de 36 m²", "quartier": "Neuilly-sur-Marne (93330)", "prix": 165000, "surface": 35.9, "pieces": 0, "chambres": 0, "dpe": "vierge", "statut": "", "desc": "35,9 m² de surface de vente, quartier Joliot-Curie.", "scene": "commerce", "lien": "https://www.seloger.com/annonce/achat/ile-de-france/seine-saint-denis-93/neuilly-sur-marne-93330/261CG8K928AX", "photo": "https://cdnihddipa.cloudimg.io/5/1/7/2/5172a3d4-6845-4af1-8ae9-bbe0e3c05d5b.jpg?ci_seal=f4eedcafee0d4d110d0aa39a4040da0a0db34a5e&w=525&h=394"},
    {"ref": "LB-14", "type": "Maison", "titre": "Maison familiale de 209 m²", "quartier": "Ableiges (95450)", "prix": 335000, "surface": 209, "pieces": 8, "chambres": 5, "dpe": "F", "statut": "Nouveau", "desc": "209 m² sur 515 m² de terrain au hameau de La Villeneuve-Saint-Martin : véranda sur le jardin, studio indépendant, sous-sol total avec grand garage. Travaux de rénovation à prévoir.", "scene": "meuliere", "lien": "https://www.seloger.com/annonce/achat/ile-de-france/val-d-oise-95/ableiges-95450/269TIZ7GPK53", "photo": "https://cdnihddipa.cloudimg.io/8/6/a/c/86ac766a-c1a1-4033-8414-490c130d8f04.png?w=525&h=394"}
  ];

  var DPE_COLORS = { A: "#1a8f4a", B: "#4fa83d", C: "#a3c53a", D: "#e3c22b", E: "#e89a2c", F: "#d9622b", G: "#c0262d" };
  var fmt = new Intl.NumberFormat("fr-FR");

  function scene(kind) {
    var sky = '<rect width="400" height="300" fill="var(--stone)"/>';
    var ground = '<rect y="240" width="400" height="60" fill="color-mix(in srgb, var(--wine) 10%, var(--stone))"/>';
    var stroke = 'fill="none" stroke="var(--wine)" stroke-width="3"';
    var s = {
      longere: '<path ' + stroke + ' d="M30 240 V150 H370 V240 M20 150 L60 100 H340 L380 150"/><g ' + stroke + '><rect x="60" y="170" width="36" height="44"/><rect x="130" y="170" width="36" height="44"/><path d="M200 240 V175 H236 V240"/><path d="M270 240 V170 a35 35 0 0 1 70 0 V240"/></g>',
      immeuble: '<path ' + stroke + ' d="M110 240 V60 H290 V240 M100 60 H300"/><g ' + stroke + '><rect x="130" y="80" width="30" height="45"/><rect x="185" y="80" width="30" height="45"/><rect x="240" y="80" width="30" height="45"/><rect x="130" y="150" width="30" height="45"/><rect x="185" y="150" width="30" height="45"/><rect x="240" y="150" width="30" height="45"/><path d="M120 130 H280 M120 200 H280"/></g><path ' + stroke + ' d="M188 240 V210 H212 V240"/>',
      meuliere: '<path ' + stroke + ' d="M100 240 V120 H300 V240 M85 120 L200 55 L315 120"/><g ' + stroke + '><rect x="125" y="140" width="40" height="50"/><rect x="235" y="140" width="40" height="50"/><path d="M180 240 V195 H220 V240"/><path d="M185 95 H215 V112 H185 Z"/></g><circle cx="345" cy="200" r="32" fill="color-mix(in srgb, var(--ok) 35%, var(--stone))"/>',
      plainpied: '<path ' + stroke + ' d="M60 240 V160 H340 V240 M45 160 L200 100 L355 160"/><g ' + stroke + '><rect x="90" y="180" width="50" height="40"/><rect x="260" y="180" width="50" height="40"/><path d="M180 240 V185 H220 V240"/></g><circle cx="365" cy="205" r="28" fill="color-mix(in srgb, var(--ok) 35%, var(--stone))"/>',
      commerce: '<path ' + stroke + ' d="M60 240 V90 H340 V240 M50 90 H350"/><g ' + stroke + '><path d="M60 125 H340"/><path d="M80 125 l20 -20 h200 l20 20"/><rect x="85" y="145" width="140" height="80"/><path d="M250 240 V145 H315 V240"/></g>',
      terrain: '<path ' + stroke + ' stroke-dasharray="10 8" d="M60 255 L130 205 H330 L270 285 H60 Z"/><circle cx="90" cy="190" r="24" fill="color-mix(in srgb, var(--ok) 35%, var(--stone))"/><circle cx="330" cy="175" r="30" fill="color-mix(in srgb, var(--ok) 30%, var(--stone))"/>'
    }[kind] || "";
    return '<svg viewBox="0 0 400 300" role="img" aria-label="Illustration en attendant la photo">' + sky + ground + s + '</svg>';
  }

  // Même adresse que les pages générées par outils/pages-villes.py (/biens/<slug>/)
  function slug(b) {
    var ville = b.quartier.replace(/\s*\(.*\)/, "");
    return (b.titre + " " + ville + " " + b.ref).normalize("NFKD").replace(/[\u0300-\u036f]/g, "")
      .replace(/[^\x00-\x7f]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
  }

  function card(b) {
    var badges = '<span class="badge">' + b.type + '</span>' + (b.statut ? '<span class="badge status">' + b.statut + '</span>' : '') + (b.exemple ? '<span class="badge">Exemple</span>' : '');
    var media = b.photo ? '<img src="' + b.photo + '" alt="' + b.titre + ', ' + b.quartier + '" width="525" height="394" loading="lazy" referrerpolicy="no-referrer" data-scene="' + b.scene + '">' : scene(b.scene);
    var specs = b.type === "Local commercial"
      ? '<div><dt>Surface de vente</dt><dd>' + fmt.format(b.surface) + ' m²</dd></div><div><dt>Prix / m²</dt><dd>' + fmt.format(Math.round(b.prix / b.surface)) + ' €</dd></div><div><dt>Usage</dt><dd>Commerce</dd></div>'
      : b.type === "Terrain"
      ? '<div><dt>Terrain</dt><dd>' + fmt.format(b.surface) + ' m²</dd></div><div><dt>Prix / m²</dt><dd>' + fmt.format(Math.round(b.prix / b.surface)) + ' €</dd></div><div><dt>Statut</dt><dd>Constructible</dd></div>'
      : '<div><dt>Surface</dt><dd>' + fmt.format(b.surface) + ' m²</dd></div><div><dt>Pièces</dt><dd>' + b.pieces + '</dd></div><div><dt>Chambres</dt><dd>' + b.chambres + '</dd></div>';
    var dpe = DPE_COLORS[b.dpe] ? '<span class="dpe">DPE <b style="background:' + DPE_COLORS[b.dpe] + '">' + b.dpe + '</b></span>' : (b.dpe ? '<span class="dpe">DPE ' + b.dpe + '</span>' : (b.type === "Terrain" ? '<span class="dpe">DPE non requis</span>' : '<span class="dpe">DPE sur l\'annonce</span>'));
    var voir = b.lien ? '<a class="ref" href="' + b.lien + '" target="_blank" rel="noopener">Voir l\'annonce sur SeLoger</a>' : '<span class="ref">Réf. ' + b.ref + '</span>';
    return '<article class="card" data-type="' + b.type + '">' +
      '<div class="card-media">' + media + '<div class="badges">' + badges + '</div></div>' +
      '<div class="card-body"><div class="card-top"><div><h3><a href="/biens/' + slug(b) + '/">' + b.titre + '</a></h3><div class="where">' + b.quartier + '</div></div><div class="price">' + fmt.format(b.prix) + ' €</div></div>' +
      '<dl class="specs">' + specs + '</dl><p class="desc">' + b.desc + '</p></div>' +
      '<div class="card-foot">' + dpe + voir + '<a class="btn btn-wine" href="#contact" data-ref="' + b.ref + '">Demander une visite</a></div>' +
      '</article>';
  }

  var list = document.getElementById("listings");
  function render(filter) {
    var items = BIENS.filter(function (b) { return filter === "tous" || b.type === filter; });
    var cnt = document.getElementById("count-biens"); if (cnt) cnt.textContent = items.length + (items.length > 1 ? " biens" : " bien");
    list.scrollLeft = 0;
    list.innerHTML = items.length ? items.map(card).join("") : '<div class="empty">Aucun bien de ce type pour le moment. Laissez-moi un message, je vous préviens dès qu\'un bien correspond.</div>';
  }
  // Si une photo ne se charge pas, on affiche l'illustration à la place
  list.addEventListener("error", function (e) {
    var img = e.target;
    if (img.tagName === "IMG" && img.dataset.scene) { img.outerHTML = scene(img.dataset.scene); }
  }, true);
  render("tous");

  document.querySelectorAll(".chip").forEach(function (chip) {
    chip.addEventListener("click", function () {
      document.querySelectorAll(".chip").forEach(function (c) { c.setAttribute("aria-pressed", "false"); });
      chip.setAttribute("aria-pressed", "true");
      render(chip.dataset.filter);
    });
  });

  // « Demander une visite » pré-remplit le formulaire de contact
  list.addEventListener("click", function (e) {
    var a = e.target.closest("[data-ref]");
    if (!a) return;
    document.getElementById("ct-bien").value = a.dataset.ref;
    document.getElementById("ct-objet").value = "Visiter un bien";
    var msg = document.getElementById("ct-message");
    if (!msg.value) msg.value = "Bonjour, je souhaite visiter le bien " + a.dataset.ref + ". Merci de me recontacter.";
  });

  // Envoi des formulaires vers Netlify Forms, sans quitter la page
  var PREVIEW = !!window.__LB_PREVIEW__;
  function wire(form, okText) {
    var status = form.querySelector(".form-status");
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var missing = Array.prototype.filter.call(form.querySelectorAll("[required]"), function (el) {
        return el.type === "checkbox" ? !el.checked : !el.value.trim() || (el.type === "email" && !/^\S+@\S+\.\S+$/.test(el.value));
      });
      if (missing.length) {
        status.className = "form-status err"; status.hidden = false;
        status.textContent = "Merci de compléter : " + missing.map(function (el) {
          var l = form.querySelector('label[for="' + el.id + '"]'); return l ? l.childNodes[0].textContent.trim() : "le consentement";
        }).join(", ") + ".";
        missing[0].focus();
        return;
      }
      if (PREVIEW) {
        status.className = "form-status ok"; status.hidden = false;
        status.textContent = "Aperçu : le formulaire fonctionne. Une fois le site en ligne sur Netlify, la demande arrivera dans votre boîte mail.";
        return;
      }
      var btn = form.querySelector('button[type="submit"]'); btn.disabled = true;
      fetch("/", { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" }, body: new URLSearchParams(new FormData(form)).toString() })
        .then(function (r) { if (!r.ok) throw new Error(r.status); form.reset(); status.className = "form-status ok"; status.textContent = okText; })
        .catch(function () { status.className = "form-status err"; status.textContent = "L'envoi n'a pas abouti. Vérifiez votre connexion et réessayez, ou appelez directement."; })
        .finally(function () { status.hidden = false; btn.disabled = false; });
    });
  }
  wire(document.getElementById("form-estimation"), "Merci ! Votre demande d'estimation est bien reçue. Je vous rappelle sous 24 heures ouvrées. À très vite, Lou");
  wire(document.getElementById("form-contact"), "Merci, votre message est bien arrivé ! Je vous réponds sous 24 heures ouvrées. Lou");

  document.getElementById("year").textContent = new Date().getFullYear();
  // Menu mobile
  var tgl = document.querySelector(".menu-toggle"), menu = document.getElementById("menu");
  if (tgl && menu) {
    tgl.addEventListener("click", function () {
      var open = tgl.getAttribute("aria-expanded") !== "true";
      tgl.setAttribute("aria-expanded", String(open)); tgl.setAttribute("aria-label", open ? "Fermer le menu" : "Ouvrir le menu");
      document.body.classList.toggle("menu-open", open);
    });
    menu.addEventListener("click", function (e) { if (e.target.closest("a")) { tgl.setAttribute("aria-expanded", "false"); tgl.setAttribute("aria-label", "Ouvrir le menu"); document.body.classList.remove("menu-open"); } });
  }
  // Barre du bas : masquée quand un formulaire est à l'écran
  var bar = document.getElementById("sticky-cta");
  if (bar && "IntersectionObserver" in window) {
    var seen = new Set();
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) seen.add(e.target); else seen.delete(e.target); });
      bar.classList.toggle("is-hidden", seen.size > 0);
    }, { threshold: 0.15 });
    document.querySelectorAll(".form, .site-footer").forEach(function (el) { io.observe(el); });
  }
})();
