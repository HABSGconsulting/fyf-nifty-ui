/* Fund Your Freedom: sign-in gate for downloads.
   Today there is no sign-in yet, so FYF.auth.user() is always null and a gated button shows the "sign in" note.
   When the login is built (Clerk, see docs/FYF_LOGIN_AND_REPORTS.md), only user() and signIn() change here.
   The PDF itself is served by /api/pdf/<name>, which must check the session on the server; this file is not protection. */
(function () {
  "use strict";
  var FYF = (window.FYF = window.FYF || {});
  var PDF_ROUTE = "/api/pdf/";           // server function, to be built with the login
  var TEXT = {
    en: { h: "Sign in to download", p: "The PDF reports are free for signed-in members. Sign-in is opening soon.", b: "Close" },
    hi: { h: "डाउनलोड के लिए साइन इन करें", p: "PDF रिपोर्ट साइन इन किए हुए सदस्यों के लिए निःशुल्क हैं। साइन इन जल्द शुरू होगा।", b: "बंद करें" }
  };
  function lang() { return (document.documentElement.lang || "en").slice(0, 2) === "hi" ? "hi" : "en"; }

  function note() {
    var t = TEXT[lang()], old = document.getElementById("fyfAuthNote");
    if (old) old.remove();
    var d = document.createElement("div");
    d.id = "fyfAuthNote"; d.setAttribute("role", "dialog"); d.setAttribute("aria-modal", "true");
    d.style.cssText = "position:fixed;inset:0;z-index:1000;display:flex;align-items:center;justify-content:center;background:rgba(0,0,0,.45);padding:16px";
    d.innerHTML = '<div style="background:var(--fyf-card,#fff);color:var(--fyf-ink,#111);max-width:380px;width:100%;border-radius:14px;padding:22px;box-shadow:0 10px 40px rgba(0,0,0,.3);font-family:var(--fyf-sans,system-ui)">' +
      '<h3 style="margin:0 0 8px;font-size:18px"></h3><p style="margin:0 0 16px;line-height:1.5"></p>' +
      '<button type="button" style="padding:9px 16px;border-radius:9px;border:1px solid var(--fyf-line,#ccc);background:var(--fyf-soft,#f3f3f3);color:inherit;font-weight:600;cursor:pointer"></button></div>';
    d.querySelector("h3").textContent = t.h; d.querySelector("p").textContent = t.p; d.querySelector("button").textContent = t.b;
    function close() { d.remove(); document.removeEventListener("keydown", esc); }
    function esc(e) { if (e.key === "Escape") close(); }
    d.addEventListener("click", function (e) { if (e.target === d || e.target.tagName === "BUTTON") close(); });
    document.addEventListener("keydown", esc);
    document.body.appendChild(d);
    d.querySelector("button").focus();
  }

  FYF.auth = {
    user: function () { return null; },                       // replaced when the login is wired
    requireLogin: function (action) { if (FYF.auth.user()) return action(); note(); },
    download: function (name) { FYF.auth.requireLogin(function () { window.location.href = PDF_ROUTE + encodeURIComponent(name); }); }
  };

  document.addEventListener("click", function (ev) {
    var el = ev.target.closest && ev.target.closest("[data-pdf]");
    if (!el) return;
    ev.preventDefault();
    FYF.auth.download(el.getAttribute("data-pdf"));
  });
})();
