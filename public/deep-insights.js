// FYF Markets Terminal: pop-up text for the three Deep Read boxes.
// app.js opens these through window.FYF_TM_EXTRA[topic], in the same slide-in drawer as every other box.
// Each deep-panel script hands its data to FYF_DEEP_SET once it has loaded, which fills the key-number tiles.
(function () {
  "use strict";
  function n(v, d) { return (v == null || isNaN(v)) ? "—" : Number(v).toLocaleString("en-IN", { minimumFractionDigits: d, maximumFractionDigits: d }); }
  function sg(v, d, u) { return (v == null || isNaN(v)) ? "—" : (v > 0 ? "+" : v < 0 ? "−" : "") + n(Math.abs(v), d) + (u || ""); }

  function ord(v) { v = Math.round(v); var t = ["th", "st", "nd", "rd"], m = v % 100; return v + (t[(m - 20) % 10] || t[m] || t[0]); }

  var X = window.FYF_TM_EXTRA = window.FYF_TM_EXTRA || {};

  X.deep = {
    kicker: "DEEP READ · TODAY IN THE WHOLE RECORD",
    title: "How Unusual Is This, Measured",
    metrics: [],
    what: "This box places the latest session inside the full record. It compares today's move with the usual size of a move, shows how directly the last 30 days travelled, shows where the index sits against its long-run average and its high, and draws the shape of all daily returns. Every figure comes from past index closes and shows how many sessions it rests on.",
    mislead: "A single percentile or a \"1 in N days\" figure can sound like a verdict. A move that ranks high within one year can be ordinary across the whole record, and a calm reading can sit just before a stretch of wide swings. These are descriptions of a past sample, not signals about what comes next.",
    mechanism: "Today's return is divided by the usual daily size (a standard deviation) to give a number of sigmas, and that number is ranked against past sessions. The same idea is applied to the 30-day path, to the gap from the 200-day average and to the spread of all daily returns, where the extreme days are more frequent than a bell curve would suggest.",
    question: "Before reading anything into today's move, ask: is it large against its own record, or only large to my eye?",
    guide: { href: "https://guides.fundyourfreedom.in/daily-standard-deviation-sigma/", label: "Read the full guide: Daily Standard Deviation & Sigma →" }
  };

  X.deep2 = {
    kicker: "DEEP READ II · CROSS-MARKET",
    title: "Linked Markets, Volatility & Scheduled Events",
    metrics: [],
    what: "Three views sit in this box. The first shows how the NIFTY 50 has moved alongside other markets such as the rupee, crude oil and a US index. The second is a volatility model that estimates how wide daily swings usually are and how quickly an unusual stretch fades. The third lines up past scheduled events, such as the Union Budget and policy meetings, and shows how the index moved before and after them.",
    mislead: "Two series that move together are not shown to cause each other, and the link changes with time, which is why ranges and sample sizes are shown. The model's volatility figure is a smoothed picture of recent swings, not a forecast. An event average can hide very different outcomes from one event to the next.",
    mechanism: "Correlation compares day-to-day changes in two series over a stated window. The volatility model gives recent days more weight and lets the estimate drift back toward its long-run level. The event study places every past event on day zero, averages the index path around it and sets it beside the size of an ordinary day.",
    question: "When two lines seem to move together, or a model says swings are fading, how much of that is already allowed for in your plan?",
    guide: { href: "https://guides.fundyourfreedom.in/implied-vs-realised-volatility-india-vix/", label: "Read the full guide: Implied vs Realised Volatility →" }
  };

  X.deep3 = {
    kicker: "VALUATION · NSE INDICES",
    title: "Valuation in History: P/E, Earnings and What Followed",
    metrics: [],
    what: "This box shows where the NIFTY 50 price-to-earnings ratio sits against its own history, how earnings and valuation have each contributed to past index moves, and what three-year returns followed from different starting valuation levels.",
    mislead: "A ratio near its median does not say the market is cheap or fair, and a stretched one does not say a fall is due. NSE changed the index P/E from standalone to consolidated earnings on 31 March 2021, so comparisons across that date need care. The box therefore shows the whole record and the consistent period after it. The three-year table rests on very few independent periods.",
    mechanism: "P/E is the index level divided by the earnings behind it, so it can rise because prices rose or because earnings fell. It is read as a percentile against past values on the same basis. For the forward table, past days are grouped into five valuation ranges and the next three years' return is shown for each range.",
    question: "Which part of what you hold or plan depends on valuation staying where it is, and which part does not?",
    guide: { href: "https://guides.fundyourfreedom.in/nifty-pe-march-2021-shift/", label: "Read the full guide: The March 2021 NIFTY P/E Shift →" }
  };

  // Called by each deep-panel script with its loaded data.
  window.FYF_DEEP_SET = function (key, D) {
    try {
      if (key === "deep") {
        var T = D.today, R = D.range;
        X.deep.metrics = [["Latest session", sg(T.ret_pct, 2, "%")], ["Against usual size", sg(T.ewma_z, 2, "σ")],
          ["Larger than (1Y moves)", n(T.rank_abs_1y, 0) + "%"], ["Below the high", sg(R.dd_from_ath_pct, 2, "%")]];
      } else if (key === "deep2") {
        var V = D.volatility, G = V.garch;
        X.deep2.metrics = [["Model volatility (annual)", n(G.current_vol_ann_pct, 1) + "%"], ["Realised, 20 days", n(V.realised.d20, 1) + "%"],
          ["India VIX", n(V.vix.current, 2)], ["Swing half-life", n(G.half_life_days, 0) + " days"]];
      } else if (key === "deep3") {
        var C = D.current;
        X.deep3.metrics = [["P/E", n(C.pe, 2) + "×"], ["Percentile, after Mar 2021", ord(C.pe_pctile_post)],
          ["P/B", n(C.pb, 2) + "×"], ["Dividend yield", n(C.dy, 2) + "%"]];
      }
    } catch (e) { /* tiles stay empty; the text still works */ }
  };
})();
