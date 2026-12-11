---
title: "वॉटरफॉल कैलेंडर, सेतु (ब्रिज) और चलते औसत कैसे पढ़ें"
slug: "waterfall-calendar-bridges-moving-averages"
description: "वॉटरफॉल कैलेंडर और उसके सेतु कैसे पढ़ें, सप्ताहांत के बाद का कदम बड़ा क्यों दिख सकता है, और 30-दिन की खिड़की में 200-दिन का औसत लगभग समतल क्यों दिखता है।"
canonical: "https://markets.fundyourfreedom.in/hi/guides/waterfall-calendar-bridges-moving-averages/"
lang: "hi"
track: "Charts"
terminal_section: "वॉटरफॉल कैलेंडर"
terminal_anchor: "/#waterfallWrap"
last_reviewed: "2026-12-09"
domain: "markets"
level: "applied"
prerequisites: ["average-median-mode", "reading-charts-axes-scales"]
also_covers: ["200-Day Moving Average (SMA 200)", "Weekend Price Gaps", "Monthly Return Waterfall Charts"]
---

# वॉटरफॉल कैलेंडर, सेतु (ब्रिज) और चलते औसत कैसे पढ़ें

*इस मार्गदर्शिका को पढ़ने के बाद आप जान जाएँगे कि वॉटरफॉल कैलेंडर और उसके सेतु कैसे पढ़ें, सप्ताहांत के बाद का कदम बड़ा क्यों दिख सकता है, और 30-दिन की खिड़की में 200-दिन का औसत लगभग समतल क्यों दिखता है।*

नील चार्ट खोलता है और दो प्रश्न पूछता है। "सप्ताहांत के बाद एक बड़ा कदम क्यों दिखता है? और जब मूल्य उछल-कूद कर रहा है, तब 200-दिन की रेखा लगभग सीधी क्यों है?"

---

## वॉटरफॉल कैलेंडर कैसे पढ़ें

**इस मार्गदर्शिका में वॉटरफॉल कैलेंडर हर व्यापारिक दिन के बंद-से-बंद कदम को स्तंभ के रूप में कैलेंडर दिनांक पर सजाता है।** ऊपर का कदम एक रंग में और नीचे का कदम दूसरे रंग में। सभी स्तंभ मिलकर अवधि का कुल बदलाव बनाते हैं।

**सेतु (Bridge) उन दिनों को चिह्नित करता है जब दो स्तंभों के बीच बाज़ार बंद था।** इसके तीन रूप हैं:

- **सप्ताहांत सेतु:** शुक्रवार और सोमवार के बीच शनिवार और रविवार।
- **अवकाश सेतु:** दो व्यापारिक दिनों के बीच बाज़ार का अवकाश।
- **विशेष सत्र टिप्पणी:** सप्ताहांत या अवकाश का विशेष सत्र, जैसे बजट का रविवार। सेतु उसके दोनों ओर बँट जाता है।

सेतु याद दिलाता है कि पास-पास के दो स्तंभ सदैव समान कैलेंडर समय के नहीं होते।

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="वॉटरफॉल कदम और 200-दिन के औसत की संरचना">
  <title>वॉटरफॉल कदम और 200-दिन के औसत की संरचना</title>
  <desc>वॉटरफॉल कैलेंडर गैर-व्यापारिक दिनों पर सेतु कैसे बनाता है, और 200-दिन का औसत धीमे क्यों चलता है: प्रत्येक नया सत्र कुल गणना का केवल 1/200वाँ भाग बदलता है।</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="waterfall-calendar-bridges-moving-averages-hi__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="waterfall-calendar-bridges-moving-averages-hi__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#3730A3" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#3730A3" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="waterfall-calendar-bridges-moving-averages-hi__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="waterfall-calendar-bridges-moving-averages-hi__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="waterfall-calendar-bridges-moving-averages-hi__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="waterfall-calendar-bridges-moving-averages-hi__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#waterfall-calendar-bridges-moving-averages-hi__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#waterfall-calendar-bridges-moving-averages-hi__blurShadow)"/>
  </g>

  <g id="waterfall-calendar-bridges-moving-averages-hi__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="172" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">वॉटरफॉल कदम और 200-दिन के औसत की संरचना</text>
    <text x="960" y="226" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.40s;"><rect x="200" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><circle cx="375" cy="362" r="32" fill="#0F766E"/><text x="375" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">1</text><text x="375" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">दैनिक बंद कदम</text><text x="375" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">पिछले व्यापारिक बंद से</text><text x="375" y="545" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">अंतर मापता है (उदा.</text><text x="375" y="575" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">शुक्रवार से सोमवार</text><text x="375" y="605" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">सप्ताहांत सेतु के 3</text><text x="375" y="635" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">कैलेंडर दिनों को जोड़ता</text><text x="375" y="665" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">है)।</text></g><line x1="556" y1="580" x2="584" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.60s;"/><polygon points="584,580 572,571 572,589" fill="#64748B" class="svga-late" style="animation-delay:0.60s;"/><g class="svga-btn" style="animation-delay:0.75s;"><rect x="590" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#3730A3" stroke-width="3"/><circle cx="765" cy="362" r="32" fill="#3730A3"/><text x="765" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">2</text><text x="765" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">गैर-व्यापारिक सेतु</text><text x="765" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">बंद दिनों (सप्ताहांत या</text><text x="765" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">अवकाश) को दर्शाता है जहाँ</text><text x="765" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">अगला सत्र खुलने से पहले</text><text x="765" y="617" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">नए समाचार एकत्र होते हैं।</text></g><line x1="946" y1="580" x2="974" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.95s;"/><polygon points="974,580 962,571 962,589" fill="#64748B" class="svga-late" style="animation-delay:0.95s;"/><g class="svga-btn" style="animation-delay:1.10s;"><rect x="980" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><circle cx="1155" cy="362" r="32" fill="#C2410C"/><text x="1155" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">3</text><text x="1155" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">घूर्णन औसत (SMA</text><text x="1155" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">200)</text><text x="1155" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">सबसे पुराना बंद (200 दिन</text><text x="1155" y="573" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">पूर्व) बाहर निकलता है और</text><text x="1155" y="603" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">नया जुड़ता है; 30 दिनों</text><text x="1155" y="633" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">में 200 में से 170 आँकड़े</text><text x="1155" y="663" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">अपरिवर्तित रहते हैं।</text></g><line x1="1336" y1="580" x2="1364" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:1.30s;"/><polygon points="1364,580 1352,571 1352,589" fill="#64748B" class="svga-late" style="animation-delay:1.30s;"/><g class="svga-btn" style="animation-delay:1.45s;"><rect x="1370" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#DC2626" stroke-width="3"/><circle cx="1545" cy="362" r="32" fill="#DC2626"/><text x="1545" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">4</text><text x="1545" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">1/200वाँ प्रभाव</text><text x="1545" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">मंदक</text><text x="1545" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">आने वाले और जाने वाले बंद</text><text x="1545" y="573" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">मूल्य में 2,000 अंक का</text><text x="1545" y="603" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">बड़ा अंतर भी 200-दिन के</text><text x="1545" y="633" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">औसत को केवल 10 अंक हिला</text><text x="1545" y="663" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">पाता है।</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">वॉटरफॉल कैलेंडर गैर-व्यापारिक दिनों पर सेतु कैसे बनाता है, और 200-दिन का औसत धीमे क्यों चलता है: प्रत्येक नया सत्र कुल गणना का केवल 1/200वाँ भाग बदलता है।</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## कदम आपस में जुड़ते हैं

**बंद-से-बंद कदम एक व्यापारिक दिन के बंद मूल्य और पिछले व्यापारिक दिन के बंद मूल्य का अंतर है।** यहाँ निफ्टी 50 का वास्तविक उदाहरण है:

| बंद दिनांक | स्तर | कदम (अंक) | कदम (%) |
| --- | --- | --- | --- |
| शुक्र 4 दिस 2026 | 25,698.90 | लागू नहीं | लागू नहीं |
| सोम 7 दिस | 25,921.20 | +222.30 | +0.87% |
| मंगल 8 दिस | 25,935.35 | +14.15 | +0.05% |
| बुध 9 दिस | 25,963.35 | +28.00 | +0.11% |

तीनों कदम मिलकर +264.45 अंक बनते हैं, जो ठीक 25,963.35 − 25,698.90 है। अलग वर्षों के बीच तुलना के लिए प्रतिशत अधिक उपयोगी होते हैं।

---

## सप्ताहांत के बाद का कदम बड़ा क्यों दिखता है

**सप्ताहांत कदम एक व्यापारिक कदम है जो तीन कैलेंडर दिन समेटता है।** शुक्रवार के बंद से सोमवार के बंद तक शनिवार और रविवार आते हैं, जब बाज़ार बंद रहता है। इस बीच हुई किसी भी घटना को दर्शाने का पहला अवसर सोमवार का कदम होता है।

क्या इससे सप्ताहांत कदम बड़े हो जाते हैं? सितंबर से दिसंबर 2026 के निफ्टी 50 आँकड़ों में 11 नियमित शुक्रवार-से-सोमवार कदमों का औसत आकार 1.08% रहा, जबकि सभी 67 कदमों का औसत 0.77% था। दिशाएँ मिली-जुली रहीं। केवल 11 सप्ताहांत होने से यह एक अवधि का विवरण है, कोई नियम नहीं।

---

## 200-दिन का औसत क्या होता है

**200-दिन का सरल चलता औसत (SMA 200) पिछले 200 बंद स्तरों का औसत है।** हर व्यापारिक दिन सबसे नया बंद जुड़ता है और सबसे पुराना बाहर निकलता है।

**सरल नियम: रेखा नए जुड़ने वाले और बाहर निकलने वाले दिन के अंतर के 1/200वें भाग से हिलती है।** यदि आज का बंद बाहर निकलने वाले बंद से 2,000 अंक ऊपर है, तो औसत केवल 10 अंक चढ़ता है।

यह रेखा पीछे भी चलती है। 200-दिन के औसत के बंद स्तरों की औसत आयु लगभग 100 दिन होती है, इसलिए यह आज को नहीं, वरन पिछले 200 दिनों के मध्य को दर्शाती है।

---

## 30 दिनों में यह सीधी क्यों दिखती है

**30 दिनों में 200 में से केवल 30 बंद स्तर बदलते हैं।** शेष 170 औसत में बने रहते हैं। इसलिए मूल्य के उछलने पर भी रेखा धीरे हिलती है।

निफ्टी 50 का वास्तविक उदाहरण, 1 जनवरी से 9 दिसंबर 2026 के 232 दैनिक बंद स्तरों से (9 दिसंबर 2026 को प्राप्त):

- 9 दिसंबर तक के 30 सत्रों में सूचकांक लगभग 14% चढ़ा — लगभग 22,750 से 25,963 तक। उस अवधि में यह 22,699 से 26,151 के बीच रहा।
- उन्हीं 30 सत्रों में SMA 200 लगभग 24,084 से लगभग 24,004 पर आया — 0.33% की कमी।
- उस अवधि में रेखा का कुल फैलाव लगभग 0.3% था, जबकि मूल्य का लगभग 15%।

मूल्य चढ़ने के बावजूद रेखा हल्की नीचे आई। जो 30 पुराने बंद बाहर निकले (5 जनवरी से मध्य फरवरी) उनका औसत लगभग 25,600 था। जो 30 नए बंद जुड़े उनका औसत लगभग 25,065 था। ऊँचा पुराना खंड बाहर गया और थोड़ा नीचा नया खंड जुड़ा, इसलिए औसत हल्का नीचे सरका।

मूल्य के पैमाने पर बने चार्ट में 0.3% की हलचल सीधी रेखा जैसी दिखती है।

---

## वर्णनात्मक, कोई संकेत नहीं

**चलता औसत बताता है कि मूल्य औसत रूप से कहाँ रहे हैं।** 9 दिसंबर 2026 को निफ्टी अपने लगभग 24,000 के 200-दिन के औसत से लगभग 8% ऊपर बंद हुआ। यह केवल बताता है कि मूल्य अपने हालिया इतिहास के सामने कहाँ बैठा है।

यह खरीदने या बेचने का संकेत नहीं है। यह मार्गदर्शिका क्रॉसओवर का उपयोग नहीं करती और आगे क्या होगा इस पर कुछ नहीं कहती।

---

## जिज्ञासु पाठकों के लिए

नया SMA = पुराना SMA + (नया बंद − सबसे पुराना बंद) ÷ 200। 30 दिनों में SMA ऐसे 30 पदों के जोड़ से बदलता है। उदाहरण में (25,065 − 25,602) × 30 ÷ 200 ≈ −80 अंक, जो 24,084 का −0.33% है।

---

## नील पर वापसी

नील फिर देखता है। सोमवार का स्तंभ सप्ताहांत सेतु के पार एक कदम है। सीधी रेखा में 170 बंद स्तर वही रहते हैं और केवल 30 बदलते हैं। वह कहता है, "तो रेखा धीरे इसलिए हिलती है क्योंकि उसका अधिकतर भाग वहीं टिका रहता है।"

---

## याद रखने योग्य एक प्रश्न

*जब कोई स्तंभ ऊँचा दिखे या लंबा चलता औसत सीधा दिखे, तो क्या मैं स्तंभ के पीछे का सेतु और औसत में टिके पुराने बंद स्तर देख रहा हूँ?*

**सीधी बात:** बंद-से-बंद कदम, कैलेंडर सेतु और चलते औसत बताते हैं कि मूल्य कहाँ रहे हैं; ये खरीदने या बेचने के संकेत नहीं हैं।

**टर्मिनल पर देखें:** [वॉटरफॉल कैलेंडर](/#waterfallWrap)

---

*यह मार्गदर्शिका केवल सामान्य शैक्षिक उद्देश्य के लिए है। यह बताती है कि चार्ट के तत्व कैसे निकाले जाते हैं और मूल्यों की भविष्यवाणी या व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।*

### आगे पढ़ें

- **संबंधित मार्गदर्शिकाएँ:** [समतल सूचकांक, सक्रिय बाज़ार](/hi/guides/flat-index-active-market/) · [ऐतिहासिक सीमाएँ को भविष्यवाणी बनाए बिना कैसे पढ़ें](/hi/guides/reading-historical-ranges/)
- **शब्दकोश पद:** [बंद-से-बंद](/hi/glossary/#close-to-close) · [सरल चलता औसत](/hi/glossary/#sma) · [सप्ताहांत सेतु](/hi/glossary/#bridge)
