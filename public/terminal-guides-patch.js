// FYF Markets Terminal -> Guides Link & Top-Bar Menu Patch
(function () {
  const GUIDE_MAP = [
    { match: ["daily close", "weekly calendar", "waterfall", "moving average"], href: "/guides/waterfall-calendar-bridges-moving-averages/", label: "Read inside: Close steps & weekly calendar ->" },
    { match: ["volatile range", "standard deviation", "sigma", "volatility cone"], href: "/guides/daily-standard-deviation-sigma/", label: "Read inside: Volatile range & daily sigma ->" },
    { match: ["sharpe", "sortino"], href: "/guides/absolute-cagr-xirr/", label: "Read inside: Returns & risk ratios ->" },
    { match: ["monthly extremes", "drawdown", "underwater", "intra-year"], href: "/guides/underwater-curves-intra-year-drawdowns/", label: "Read inside: Drawdowns & extremes ->" },
    { match: ["missing the best days", "best days", "worst days"], href: "/guides/cost-of-missing-best-days/", label: "Read inside: Cost of missing best days ->" },
    { match: ["comparable regimes", "past ranges", "temperament", "elevated swings", "direction vs width"], href: "/guides/direction-vs-width-market-temperament/", label: "Read inside: Past ranges after regimes ->" },
    { match: ["futures", "basis", "hedgers", "arbitrage"], href: "/guides/futures-hedgers-speculators-arbitrageurs/", label: "Read inside: Futures & basis mechanics ->" },
    { match: ["nifty 50", "index weight", "free-float"], href: "/guides/what-is-nifty-50/", label: "Read inside: How NIFTY 50 works ->" }
  ];

  function addGuidesToTopBar() {
    const candidates = Array.from(document.querySelectorAll("header a, header button, nav a, nav button"));
    const methEl = candidates.find((el) => /methodology/i.test((el.textContent || "").trim()));
    if (methEl && methEl.parentElement) {
      const exists = methEl.parentElement.querySelector('a[data-fyf-guides-nav="1"]');
      if (!exists) {
        const link = document.createElement("a");
        link.href = "/guides/";
        link.textContent = "Guides";
        link.dataset.fyfGuidesNav = "1";
        link.className = methEl.className || "fyf-guides-link";
        methEl.parentElement.insertBefore(link, methEl);
      }
    }
  }

  function injectGuideLinks() {
    const containers = Array.from(document.querySelectorAll("section, article, .card, .panel, .calc-card, .fyf-card, [id]"));
    containers.forEach((box) => {
      if (box.querySelector('a[data-fyf-guide-link="1"]') || box.querySelector(".tm-read-inside-bar")) return;
      const text = (box.textContent || "").toLowerCase();
      if (!text || text.length > 4000) return;

      for (const rule of GUIDE_MAP) {
        if (rule.match.some((kw) => text.includes(kw))) {
          const footerLink = document.createElement("div");
          footerLink.className = "tm-read-inside-bar";
          footerLink.style.cssText = "margin-top:10px;padding-top:8px;border-top:1px dashed var(--line, #e2e8f0);font-size:0.88rem;";
          const a = document.createElement("a");
          a.href = rule.href;
          a.textContent = rule.label;
          a.dataset.fyfGuideLink = "1";
          a.style.cssText = "font-weight:600;text-decoration:none;";
          footerLink.appendChild(a);
          box.appendChild(footerLink);
          break;
        }
      }
    });
  }

  function runPatch() {
    addGuidesToTopBar();
    injectGuideLinks();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", runPatch);
  } else {
    runPatch();
  }
  setTimeout(runPatch, 600);
})();
