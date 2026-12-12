---
title: "Reading Historical Ranges Without Turning Them Into Forecasts"
slug: "reading-historical-ranges"
description: "What a claim like 'the Nifty gives 12–15% a year' can and cannot tell you, and how to read a range of past returns with its sample size in view."
lang: "en"
canonical: "https://markets.fundyourfreedom.in/guides/reading-historical-ranges/"
track: "Returns & Compounding"
domain: "markets"
level: "applied"
last_reviewed: "2026-12-09"
terminal_anchor: "/#implicationsRow"
terminal_section: "Past Ranges After Comparable Regimes"
prerequisites: ["average-median-mode", "probability-plain-words", "percentiles-quartiles-ranges", "samples-windows-overlap"]
also_covers: ["Quartiles & Historical Return Bands", "Overlapping Return Windows", "History as Description Not Forecast"]
---

# Reading Historical Ranges Without Turning Them Into Forecasts

*By the end of this guide, you will know what a claim like "the Nifty gives 12–15% a year" can and cannot tell you, and how to read a range of past returns with its sample size in view.*

The range Rohan quotes covers only a minority of past windows in this data. Rohan tells his cousin Neha, "History shows the Nifty gives 12–15% a year." She asks, "Which history? Which years? How many times has it actually done that?"

---

## Why Averages Hide the Spread

**An average describes one number, but history gives many.** A long-run average can sit comfortably between a year that lost half the index's value and a year that nearly doubled it.

A better summary is a range. Sort all the past results from lowest to highest. The **median** is the middle result. The **quartiles** mark the lower quarter and upper quarter. Half of all results fall between them.

---

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/reading-historical-ranges.en.svg" alt="Bar chart comparing percentage of rolling return windows falling into the popular 12 to 15 percent band across different holding periods." loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>Nifty 50 price index historical rolling returns (2007–2026)</figcaption>
</figure>

## What the Nifty's Past Shows

This table uses month-end closes of the Nifty 50 *price* index from September 2007 to November 2026, which is the history available to this guide. Each "window" starts at a different month-end and runs for the stated number of years. Returns are annualised (CAGR).

| Window | Windows counted | Independent periods | Worst | Lower quartile | Median | Upper quartile | Best | Share below 0% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 year | 219 | 19 | −52.2% | 0.3% | 9.9% | 19.3% | 82.7% | 25% |
| 3 years | 195 | 6 | −2.1% | 7.3% | 11.1% | 14.8% | 26.4% | 2% |
| 5 years | 171 | 3 | −1.0% | 8.5% | 11.7% | 13.8% | 22.2% | 1% |
| 10 years | 111 | 1 | 5.1% | 9.6% | 11.4% | 12.6% | 14.7% | 0% |

The worst 1-year window ran from November 2007 to November 2008 (5,762.75 to 2,755.10). The best ran from November 2008 to November 2009 (2,755.10 to 5,032.70).

**Only 8% of 1-year windows, 21% of 3-year windows, 29% of 5-year windows and 38% of 10-year windows fell in the 12–15% band.** The band's lower edge sits above the median of every window length in the table.

**This is not a like-for-like test of Rohan's claim.** The table excludes dividends, and a "12–15%" claim may be a total-return figure. Check such a claim against a total-return series. [Price Index vs Total Return](/guides/price-index-vs-tri-dividend-yield/) explains the difference.

---

## Overlapping Windows Overstate Certainty

**Neighbouring windows share most of their years.** A 5-year window starting in January 2012 and one starting in February 2012 cover 59 of the same 60 months. They are not two separate pieces of evidence.

That is why the table has two sample-size columns. The 10-year row has 111 windows, but they all come from one 19-year stretch of history. Only one 10-year period fits without overlap.

**Rule of thumb: count independent periods, not windows.** Divide the years of history by the window length. Nineteen years of data gives about 19 separate 1-year periods, 6 separate 3-year periods, 3 separate 5-year periods and 1 separate 10-year period.

---

## Why Longer Windows Look Narrower

**Longer windows average out more of the year-to-year swings.** A good year and a bad year inside the same 10-year window offset each other. So the range narrows partly by arithmetic, even with fully independent periods.

The narrow 10-year range (5.1% to 14.7%) therefore says little about stability. It comes from that averaging, and from only one non-overlapping period behind it.

---

## What a Range Is Not

**A range is a description of the past, not an expectation for the future.** The lower quartile is not a floor, the upper quartile is not a target, and the worst case is only the worst case in this sample.

The sample has features of its own. It begins in the run-up to 2008, so it includes the global financial crisis and the 2020 fall. The Nifty 50 also changes its constituents over time, so its history reflects the companies that entered or stayed. That is one reason the past may not describe a single stock or a different index.

---

## For the Curious

A rolling window's annualised return is (end ÷ start)^(1 ÷ years) − 1. The number of windows is the number of months minus the window length. Independent periods are the years of history divided by the window length, rounded down. Quartiles here use linear interpolation between ranked results.

---

## Back to Rohan's Claim

Neha shows Rohan the table. "The median for 5-year windows is about 11.7%, and the sample holds only three non-overlapping five-year periods," she says. "I'd call that a description of a few stretches of history, not a promise."

---

## One Question to Keep

*How many separate, non-overlapping periods sit behind the return range I am looking at?*

**Honest reflection:** Historical ranges describe what happened in past stretches of this index. They cannot tell you which part of the range the next window will land in.

**See it on the terminal:** [Past Ranges After Comparable Regimes](/#implicationsRow)

---

*This guide is for general educational purposes only. It describes past data and does not constitute personalised financial, investment, or tax advice.*

### Continue Exploring

- **Related Guides:** [How to Read a Return: Absolute, CAGR and XIRR](/guides/absolute-cagr-xirr/) · [Underwater Curves and Intra-Year Dips](/guides/underwater-curves-intra-year-drawdowns/) · [Price Index vs Total Return](/guides/price-index-vs-tri-dividend-yield/)
- **Glossary Terms:** [CAGR](/glossary/#cagr) · [Quartile](/glossary/#quartile) · [Rolling Returns](/glossary/#rolling-returns)
