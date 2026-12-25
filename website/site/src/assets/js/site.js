// Acacia Lantern bookshop: currency choice and shop filters.
// Done by Claude Duet acting as Chief IT Officer. No cookies, no storage, no network calls.
// The chosen currency and country live only in the page address (?cur=UGX&country=UG).
(function () {
  "use strict";
  var CURS = ["UGX", "KES", "USD", "GBP", "EUR"];
  var params = new URLSearchParams(window.location.search);
  var cur = (params.get("cur") || "").toUpperCase();
  if (CURS.indexOf(cur) === -1) cur = "";

  function applyCurrency(c) {
    document.querySelectorAll("[data-about]").forEach(function (el) {
      var map = JSON.parse(el.getAttribute("data-about"));
      if (c && c !== "USD" && map[c]) {
        el.textContent = "About " + map[c] + "." + (el.dataset.sold === "amazon" ? " Amazon shows the exact price." : " You pay in US dollars.");
        el.hidden = false;
      } else {
        el.textContent = "";
        el.hidden = true;
      }
    });
    var sel = document.getElementById("cur");
    if (sel) {
      sel.value = c || "USD";
      sel.addEventListener("change", function () { sel.form.submit(); });
      var b = sel.form.querySelector("button");
      if (b) { b.hidden = true; }
    }
    cur = c;
    keepChoices();
  }

  // Carry the visitor's own choices to our other pages.
  var country = "";
  function keepChoices() {
    var q = [];
    if (cur) q.push("cur=" + cur);
    if (country) q.push("country=" + country);
    var form = document.querySelector("form.cur");
    if (form && country) {
      var h = form.elements.country || form.appendChild(document.createElement("input"));
      h.type = "hidden"; h.name = "country"; h.value = country;
    }
    document.querySelectorAll("a[href^='/']").forEach(function (a) {
      var base = a.dataset.base || a.getAttribute("href");
      if (base.indexOf("/assets/") === 0 || base.indexOf("?") !== -1) return;
      a.dataset.base = base;
      var parts = base.split("#");
      a.setAttribute("href", parts[0] + (q.length ? "?" + q.join("&") : "") + (parts[1] ? "#" + parts[1] : ""));
    });
  }

  // Amazon links: point them at the store for the buyer's country.
  var row = document.getElementById("country-row");
  var stores = row ? JSON.parse(row.dataset.stores) : null;
  function applyCountry(code) {
    var st = stores[code];
    document.querySelectorAll("a[data-amazon]").forEach(function (a) {
      var host = st[a.dataset.amazon];
      a.querySelector(".shop").textContent = host.replace("www.amazon", "Amazon");
      if (a.hostname.indexOf("www.amazon.") === 0) a.hostname = host;
    });
    document.querySelectorAll(".far").forEach(function (p) { p.hidden = !st.far; });
    row.querySelector("select").value = code;
  }
  function guessCountry() {
    var zone = "";
    try { zone = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (err) { return "ZZ"; }
    var codes = Object.keys(stores);
    for (var i = 0; i < codes.length; i++) {
      if (stores[codes[i]].zones.indexOf(zone) !== -1) return codes[i];
    }
    return /^(US\/|America\/(New_York|Chicago|Denver|Los_Angeles|Phoenix|Detroit|Anchorage|Boise|Indiana|Kentucky)|Pacific\/Honolulu)/.test(zone) ? "US" : "ZZ";
  }
  var asked = (params.get("country") || "").toUpperCase();
  if (/^[A-Z]{2}$/.test(asked)) country = asked;
  if (row) {
    if (!Object.prototype.hasOwnProperty.call(stores, country)) country = "";
    row.hidden = false;
    applyCountry(country || guessCountry());
    row.querySelector("select").addEventListener("change", function () {
      country = this.value;
      applyCountry(country);
      keepChoices();
    });
  }
  applyCurrency(cur);

  var form = document.getElementById("filters");
  if (form) {
    form.hidden = false;
    var rows = Array.prototype.slice.call(document.querySelectorAll(".rows li"));
    var count = document.getElementById("count");
    var run = function () {
      var age = form.elements.age.value, co = form.elements.company.value, fmt = form.elements.format.value;
      var shown = 0;
      rows.forEach(function (li) {
        var ok = (!age || li.dataset.age === age) && (!co || li.dataset.company === co) &&
                 (!fmt || li.dataset.formats.split(" ").indexOf(fmt) !== -1);
        li.hidden = !ok;
        if (ok) shown++;
      });
      count.textContent = shown === 1 ? "1 book" : shown + " books";
    };
    form.addEventListener("change", run);
    form.addEventListener("submit", function (e) { e.preventDefault(); run(); });
    run();
  }
})();
