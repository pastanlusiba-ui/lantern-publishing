// Acacia Lantern bookshop: currency choice and shop filters.
// Done by Claude Duet acting as Chief IT Officer. No cookies, no storage, no network calls.
// The chosen currency lives only in the page address (?cur=UGX).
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
        el.textContent = "About " + map[c] + ". You pay in US dollars.";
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
    // keep the choice when moving between our own pages
    if (c) {
      document.querySelectorAll("a[href^='/']").forEach(function (a) {
        var href = a.getAttribute("href");
        if (href.indexOf("/assets/") === 0 || href.indexOf("?") !== -1 || href.indexOf("#") === 0) return;
        a.setAttribute("href", href + "?cur=" + c);
      });
    }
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
