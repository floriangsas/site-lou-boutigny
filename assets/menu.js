// Menu mobile des pages villes
(function () {
  var tgl = document.querySelector(".menu-toggle"), menu = document.getElementById("menu");
  if (!tgl || !menu) return;
  tgl.addEventListener("click", function () {
    var open = tgl.getAttribute("aria-expanded") !== "true";
    tgl.setAttribute("aria-expanded", String(open)); tgl.setAttribute("aria-label", open ? "Fermer le menu" : "Ouvrir le menu");
    document.body.classList.toggle("menu-open", open);
  });
})();
