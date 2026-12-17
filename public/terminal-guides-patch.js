// FYF Markets Terminal — 2-Axis Temperament Polish & Drawer Guide CTAs
(function () {
  function syncTemperamentAxes() {
    const dirEl = document.getElementById("axisDirVal");
    const widthEl = document.getElementById("axisWidthVal");
    const avgEl = document.getElementById("statAvgSwing");
    const normEl = document.getElementById("statNormSwing");
    const ddEl = document.getElementById("statDrawdown");
    const copyEl = document.getElementById("regimeCopy");

    if (dirEl && copyEl) {
      const m = (copyEl.textContent || "").match(/moved\s+(?:up|down)?\s*([+-]?[0-9.]+%)/i);
      const dip = ddEl ? (ddEl.textContent || "").trim() : "";
      dirEl.textContent = (m ? "30D " + m[1] : "30D Path") + (dip ? " · Dip " + dip : "");
    }
    if (widthEl && avgEl && normEl) {
      const aNum = parseFloat((avgEl.textContent || "").replace(/[^0-9.]/g, ""));
      const nNum = parseFloat((normEl.textContent || "").replace(/[^0-9.]/g, ""));
      if (aNum > 0 && nNum > 0) {
        widthEl.textContent = (aNum / nNum).toFixed(2) + "× 1Y norm (" + Math.round(aNum) + " vs " + Math.round(nNum) + " pts)";
      }
    }
  }

  const INSIGHT_SPECS = {
    temperament: {
      kicker: "2-AXIS MARKET TEMPERAMENT",
      title: "Direction vs Swing Width Explained",
      what: "Separates where the index went over 30 trading sessions (Direction & deepest dip) from how wide daily price swings were compared to the 1-year average (Width).",
      mislead: "An 'Elevated Swings' reading does not mean a falling market—an index can advance over a month while still posting wider day-to-day ranges or interim pullbacks.",
      mechanism: "Crossing 30-day direction with the swing multiple (30D average swing vs 1Y normal swing) clarifies whether the climb has been smooth or choppy.",
      prompt: "When daily ranges are wider than normal even during an advance, how well does your time horizon match the routine bumps along the way?",
      guideHref: "https://guides.fundyourfreedom.in/direction-vs-width-market-temperament/",
      guideLabel: "Read the full guide: Direction vs Width →"
    },
    missing_best: {
      kicker: "BEHAVIOURAL REALITY",
      title: "Cost of Missing the Best Days Explained",
      what: "Shows how compounding over a 10-year (2,520-session) or 15-year (3,780-session) NIFTY 50 window changes when the single best 1, 5, 10, or 20 trading days are missed.",
      mislead: "Stepping out during sharp swings feels protective in the moment, yet the largest up-days often occur close to the largest down-days inside turbulent stretches.",
      mechanism: "Long-term equity compounding relies on staying invested through wide daily ranges rather than trying to sidestep individual sessions.",
      prompt: "If missing just a handful of top sessions materially trims long-window ending value, how is your allocation sized so you do not feel forced to exit during noisy weeks?",
      guideHref: "https://guides.fundyourfreedom.in/cost-of-missing-best-days/",
      guideLabel: "Read the full guide: Cost of Missing Best Days →"
    },
    waterfall: {
      kicker: "WATERFALL CALENDAR & BRIDGES",
      title: "Daily Close Progression & Weekly Calendar Explained",
      what: "Tracks session-by-session NIFTY 50 closing steps across 30-day or 90-day windows alongside weekend bands, mid-week holidays, macro pins, and optional moving averages.",
      mislead: "Reading isolated daily bars without weekly calendar context or moving-average baselines can make normal multi-day swings look like a structural trend shift.",
      mechanism: "Close-to-close bridges connect consecutive trading sessions while SMA 20, SMA 50, and SMA 200 show shorter- versus longer-horizon smoothing.",
      prompt: "When you look at a 30-day or 90-day close progression, are you reacting to a single-day step or checking where price sits relative to its broader moving average?",
      guideHref: "https://guides.fundyourfreedom.in/waterfall-calendar-bridges-moving-averages/",
      guideLabel: "Read the full guide: Waterfall Calendar & Moving Averages →"
    },
    vol_cone: {
      kicker: "REALISED VOLATILITY CONE",
      title: "Volatility Range Across Horizons Explained",
      what: "Compares current annualised realised volatility across 1M, 3M, 6M, and 12M windows against historical min, median, max, and percentile bands.",
      mislead: "A calm or elevated reading on a 1-month window does not automatically mean the 6-month or 12-month volatility band is in the same percentile.",
      mechanism: "Shorter windows react faster to recent clusters of wide moves, while longer windows reflect broader multi-quarter dispersion.",
      prompt: "How does today's short-horizon volatility compare with its 1-year and full-history median before you judge whether swings are unusually wide?",
      guideHref: "https://guides.fundyourfreedom.in/daily-standard-deviation-sigma/",
      guideLabel: "Read the full guide: Routine Noise vs Daily Sigma →"
    },
    risk_adj: {
      kicker: "RISK-ADJUSTED & TAIL SUMMARY",
      title: "Sharpe, Sortino & Monthly Extremes Explained",
      what: "Summarises annualised return, volatility, Sharpe and Sortino ratios (against a 6.5% risk-free proxy), maximum drawdown, and monthly extremes.",
      mislead: "High trailing returns without drawdown and downside context can mask steep interim setbacks or extreme single-month swings.",
      mechanism: "Sharpe measures excess return per unit of total volatility, Sortino focuses on downside deviation, and monthly extremes show worst/best calendar months.",
      prompt: "Does the historical drawdown and monthly extreme range fit the holding period and temperament of the investors involved?",
      guideHref: "https://guides.fundyourfreedom.in/absolute-cagr-xirr/",
      guideLabel: "Read the full guide: Absolute, CAGR & XIRR →"
    },
    conditional: {
      kicker: "CONDITIONAL HISTORY",
      title: "Past Ranges After Comparable Regimes Explained",
      what: "Shows historical forward return distributions after sessions that shared a similar drawdown and volatility state.",
      mislead: "Historical post-regime ranges are descriptive distributions from past cycles—not guarantees or forecasts of what happens next.",
      mechanism: "Grouping past sessions by comparable state and measuring independent periods illustrates how wide subsequent outcomes have been.",
      prompt: "Given how wide the historical 25th-to-75th and min-to-max outcomes have been after similar regimes, is your plan built for a range of paths rather than one point outcome?",
      guideHref: "https://guides.fundyourfreedom.in/direction-vs-width-market-temperament/",
      guideLabel: "Read the full guide: Direction vs Width →"
    }
  };

  function renderDrawerContent(key) {
    const spec = INSIGHT_SPECS[key];
    if (!spec) return;
    const kickerEl = document.getElementById("drawerKicker");
    const titleEl = document.getElementById("drawerTitle");
    const bodyEl = document.getElementById("drawerBody");
    const drawerEl = document.getElementById("insightDrawer");
    const backdropEl = document.getElementById("drawerBackdrop");
    if (!bodyEl || !drawerEl) return;

    if (kickerEl) kickerEl.textContent = spec.kicker;
    if (titleEl) titleEl.textContent = spec.title;

    bodyEl.innerHTML = [
      '<div class="tm-drawer-sec"><h4>WHAT YOU ARE LOOKING AT</h4><p>' + spec.what + '</p></div>',
      '<div class="tm-drawer-sec"><h4>WHY THE HEADLINE CAN MISLEAD</h4><p>' + spec.mislead + '</p></div>',
      '<div class="tm-drawer-sec"><h4>HOW THE MECHANISM WORKS</h4><p>' + spec.mechanism + '</p></div>',
      '<div class="tm-drawer-prompt"><p>' + spec.prompt + '</p></div>',
      '<div class="tm-drawer-guide-cta" style="margin-top:16px;"><a href="' + spec.guideHref + '" class="tm-guide-btn" style="display:inline-block;padding:10px 16px;border-radius:8px;border:1px solid var(--teal, #0f766e);font-weight:700;text-decoration:none;">' + spec.guideLabel + '</a></div>'
    ].join("");

    drawerEl.setAttribute("aria-hidden", "false");
    drawerEl.classList.add("is-open");
    if (backdropEl) backdropEl.hidden = false;
  }

  document.addEventListener("click", function (ev) {
    const trigger = ev.target.closest("[data-drawer-btn], [data-drawer]");
    if (!trigger) return;
    const key = trigger.getAttribute("data-drawer-btn") || trigger.getAttribute("data-drawer");
    if (INSIGHT_SPECS[key]) {
      setTimeout(function () {
        renderDrawerContent(key);
      }, 25);
    }
  });

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", syncTemperamentAxes);
  } else {
    syncTemperamentAxes();
  }
  setTimeout(syncTemperamentAxes, 500);
  setTimeout(syncTemperamentAxes, 1500);
})();
