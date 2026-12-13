// Nyaox — site : menu mobile, ambiances, galerie, téléchargements (manifeste), formulaire mailto. Aucun traceur.
(function () {
  var b = document.querySelector(".menu-btn"), n = document.getElementById("nav");
  if (b && n) b.addEventListener("click", function () { var o = n.classList.toggle("open"); b.setAttribute("aria-expanded", o); });

  // Ambiances du héros : rotation douce + choix manuel
  var scenes = document.querySelectorAll(".hero .scene"), btns = document.querySelectorAll(".amb-switch button"), i = 0, timer;
  function show(a) {
    scenes.forEach(function (s) { s.classList.toggle("on", s.dataset.a === a); });
    btns.forEach(function (x) { x.setAttribute("aria-pressed", x.dataset.a === a); });
  }
  if (scenes.length) {
    var order = Array.prototype.map.call(scenes, function (s) { return s.dataset.a; });
    var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (!reduce) timer = setInterval(function () { i = (i + 1) % order.length; show(order[i]); }, 7000);
    btns.forEach(function (x) { x.addEventListener("click", function () { clearInterval(timer); show(x.dataset.a); }); });
  }

  // Apparition au défilement
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }); }, { threshold: .12 });
    document.querySelectorAll(".reveal").forEach(function (el) { io.observe(el); });
  } else document.querySelectorAll(".reveal").forEach(function (el) { el.classList.add("in"); });

  // Galerie : onglets + agrandissement
  var tabs = document.querySelectorAll(".tabs button"), shots = document.querySelectorAll(".shot");
  function filter(g) { shots.forEach(function (s) { s.style.display = s.dataset.g === g ? "" : "none"; }); tabs.forEach(function (t) { t.setAttribute("aria-selected", t.dataset.g === g); }); }
  if (tabs.length) { tabs.forEach(function (t) { t.addEventListener("click", function () { filter(t.dataset.g); }); }); filter(tabs[0].dataset.g); }
  if (shots.length) {
    var lb = document.createElement("div"); lb.className = "lightbox"; lb.setAttribute("role", "dialog"); lb.setAttribute("aria-label", "Capture agrandie");
    lb.innerHTML = '<div><img alt=""><p></p></div>'; document.body.appendChild(lb);
    shots.forEach(function (s) { s.addEventListener("click", function () { var im = s.querySelector("img"); lb.querySelector("img").src = im.src; lb.querySelector("img").alt = im.alt; lb.querySelector("p").textContent = im.alt; lb.classList.add("open"); }); });
    lb.addEventListener("click", function () { lb.classList.remove("open"); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") lb.classList.remove("open"); });
  }

  // Téléchargements : lus depuis releases.json (seules les versions validées manuellement y figurent)
  var dl = document.getElementById("downloads");
  if (dl && window.fetch) {
    fetch(dl.dataset.manifest, { cache: "no-store" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (m) {
      if (!m || !m.releases) return;
      dl.querySelectorAll("[data-platform]").forEach(function (box) {
        var pub = m.releases.filter(function (r) { return r.platform === box.dataset.platform && r.public === true; });
        var rel = pub[pub.length - 1]; // la plus récente (ajoutée en dernier)
        if (!rel) return;
        var mb = (rel.size / 1048576).toFixed(1).replace(".", ",");
        var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
        box.querySelector(".slot").innerHTML =
          '<a class="btn btn-gold" href="' + esc(rel.url) + '">Télécharger ' + esc(rel.version) + '</a>' +
          '<dl class="meta"><dt>Version</dt><dd>' + esc(rel.version) + '</dd><dt>Date</dt><dd>' + esc(rel.date) + '</dd><dt>Taille</dt><dd>' + mb + ' Mo</dd><dt>Fichier</dt><dd>' + esc(rel.file) + '</dd></dl>' +
          '<div>SHA-256 :</div><div class="sha">' + esc(rel.sha256) + '</div>' + (rel.notes ? '<p style="font-size:.9rem">' + esc(rel.notes) + '</p>' : '');
      });
    }).catch(function () {});
  }

  // Signalement : prépare un e-mail dans la messagerie du testeur, rien n'est envoyé par le site
  var f = document.getElementById("report");
  if (f) f.addEventListener("submit", function (e) {
    e.preventDefault();
    var d = new FormData(f), body = "";
    [["plateforme", "Plateforme"], ["version", "Version"], ["modele", "Modèle"], ["description", "Description"], ["etapes", "Étapes pour reproduire"], ["rapport", "Rapport technique anonymisé"]].forEach(function (k) {
      var v = (d.get(k[0]) || "").toString().trim(); if (v) body += k[1] + " :\n" + v + "\n\n";
    });
    var subject = "[Nyaox Alpha] " + d.get("plateforme") + " " + d.get("version");
    location.href = "mailto:" + f.dataset.to + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body.slice(0, 1800));
  });
})();
