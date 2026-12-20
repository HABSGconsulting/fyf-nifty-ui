/* Fund Your Freedom: the PDF buttons on the markets and economy pages.
   Each button carries data-pdf="<name>" (market, weekly, economy). A tap opens /pdf/<file>, which public/_redirects
   (written by build_guides.py) sends to the newest report on the repository's booklet-latest release.

   Sign-in is not handled here. The shared header (fyf-main /fyf-ui/header.js) moves these buttons into the header and
   marks them data-fyf-gate="pdf"; the shared sign-in script from accounts.fundyourfreedom.in then checks the visitor
   in the capture phase, before this listener runs. Signed out, it stops the tap and opens its pop-up; once signed
   in, it taps the button again and this listener opens the file. If that script is not on the page, the PDFs open
   directly. This file never sets window.FYF.auth, which belongs to the shared sign-in script.

   The old version sent the browser to /pdf names that did not exist, so Cloudflare Pages answered with the
   terminal's own HTML page and that page was saved instead of the PDF. */
(function () {
  "use strict";
  var FILES = {
    market: "fyf-market-booklet.pdf",
    weekly: "fyf-weekly-review.pdf",
    economy: "fyf-economy-report.pdf"
  };
  var FYF = (window.FYF = window.FYF || {});

  function url(name) { var f = FILES[name]; return f ? "/pdf/" + f : ""; }

  function open(name) {
    var u = url(name);
    if (!u) return false;
    var a = document.createElement("a");
    a.href = u; a.setAttribute("download", FILES[name]); a.rel = "noopener";
    a.setAttribute("data-fyf-pass", "1");            // already checked: the shared sign-in lets it through
    a.style.display = "none";
    document.body.appendChild(a); a.click(); a.remove();
    return true;
  }

  // Tell the shared sign-in which file each button gives, so "My account" lists the real file name.
  function mark() {
    var els = document.querySelectorAll("[data-pdf]");
    for (var i = 0; i < els.length; i++) {
      var u = url(els[i].getAttribute("data-pdf"));
      if (u && !els[i].hasAttribute("data-fyf-file")) els[i].setAttribute("data-fyf-file", location.origin + u);
    }
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", mark); else mark();

  FYF.pdf = { files: FILES, url: url, open: open };

  document.addEventListener("click", function (ev) {
    var el = ev.target.closest && ev.target.closest("[data-pdf]");
    if (!el || !url(el.getAttribute("data-pdf"))) return;
    ev.preventDefault();
    open(el.getAttribute("data-pdf"));
  });
})();
