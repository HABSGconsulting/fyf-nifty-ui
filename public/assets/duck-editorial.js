/* ==========================================================================
   duck-editorial.js
   Optional zero-dependency helper:
     1. Auto-wraps .duck-prose tables in .duck-table-wrap for mobile scroll.
     2. Updates .duck-progress reading bar if present.
     3. Exposes window.setDuckTheme('light' | 'cream' | 'dark').
   ========================================================================== */
(function () {
  function wrapTables() {
    document.querySelectorAll(".duck-prose table").forEach(function (tbl) {
      if (tbl.parentElement && tbl.parentElement.classList.contains("duck-table-wrap")) {
        return;
      }
      var wrap = document.createElement("div");
      wrap.className = "duck-table-wrap";
      wrap.setAttribute("role", "region");
      wrap.setAttribute("aria-label", "Table");
      wrap.setAttribute("tabindex", "0");
      tbl.parentNode.insertBefore(wrap, tbl);
      wrap.appendChild(tbl);
    });
  }

  function initProgress() {
    var bar = document.querySelector(".duck-progress");
    if (!bar) return;
    function update() {
      var doc = document.documentElement;
      var sc = doc.scrollTop || document.body.scrollTop;
      var max = (doc.scrollHeight || 1) - doc.clientHeight;
      bar.style.width = (max > 0 ? Math.min(100, Math.max(0, (sc / max) * 100)) : 0) + "%";
    }
    window.addEventListener("scroll", update, { passive: true });
    update();
  }

  window.setDuckTheme = function (theme) {
    document.documentElement.setAttribute("data-theme", theme);
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", function () {
      wrapTables();
      initProgress();
    });
  } else {
    wrapTables();
    initProgress();
  }
})();
