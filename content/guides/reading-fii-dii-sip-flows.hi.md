---
title: "FII, DII और SIP प्रवाह को कारण का अनुमान लगाए बिना कैसे पढ़ें"
slug: "reading-fii-dii-sip-flows"
description: "दैनिक FII और DII प्रवाह आँकड़े क्या दिखाते हैं, क्या नहीं दिखा सकते, और किसी प्रवाह संख्या को कहानी बनाए बिना कैसे पढ़ें।"
canonical: "https://markets.fundyourfreedom.in/hi/guides/reading-fii-dii-sip-flows/"
lang: "hi"
track: "Market Structure"
terminal_section: "पिछले प्रतिफल"
terminal_anchor: "/#returnsGrid"
last_reviewed: "2026-12-09"
domain: "markets"
level: "applied"
prerequisites: ["how-a-stock-exchange-works", "market-participants", "sip-mechanics"]
also_covers: ["Foreign vs Domestic Institutional Flows", "FII Selling and DII Buying", "Flow Data vs Market Direction"]
---

# FII, DII और SIP प्रवाह को कारण का अनुमान लगाए बिना कैसे पढ़ें

*इस मार्गदर्शिका को पढ़ने के बाद आप जान जाएँगे कि दैनिक प्रवाह आँकड़े वास्तव में क्या दिखाते हैं, क्या नहीं दिखा सकते, और किसी प्रवाह संख्या को कहानी बनाए बिना कैसे उद्धृत करें।*

एक सुर्खी (*काल्पनिक*) कहती है: "विदेशी निवेशकों की भारी बिकवाली, निफ्टी गिरा।" ईशा चाचा से कहती है, "तो बिकवाली ने बाज़ार गिरा दिया।" वे पूछते हैं, "या बाज़ार गिरने से उन्होंने बेचा? हमें कैसे पता चलेगा?"

---

## प्रवाह आँकड़े क्या दिखाते हैं

**प्रवाह आँकड़े रुपयों में दिखाते हैं कि किसने खरीदा और किसने बेचा।** हर व्यापारिक दिन NSE FII/FPI (विदेशी पोर्टफोलियो निवेशक) और DII (घरेलू संस्थान — प्रायः म्यूचुअल फंड, बीमा कंपनियाँ, बैंक और पेंशन फंड) के आँकड़े प्रकाशित करता है। शुद्ध प्रवाह खरीद घटा बिक्री है, ₹ करोड़ में।

समूह इस पर निर्भर हैं कि सौदे कैसे वर्गीकृत हुए। NSE FII/FPI आँकड़े NSDL से मिले PAN के आधार पर बनाता है। DII आँकड़े उस ग्राहक श्रेणी पर निर्भर हैं जो व्यापारिक सदस्य आदेश डालते समय चुनते हैं। ये आँकड़े [अनंतिम (प्रोविजनल) और बदलाव के अधीन](https://www.nseindia.com/reports/fii-dii) होते हैं, और अंतिम FII/FPI आँकड़े बाद में डिपॉजिटरी से आते हैं।

**हर बिक्री का एक खरीदार होता है, इसलिए प्रवाह एक ही सौदे के दो पक्ष हैं।** यदि FII शुद्ध विक्रेता हैं, तो कोई और शुद्ध खरीदार है। एक काल्पनिक दिन देखें:

| समूह | शुद्ध प्रवाह (उदाहरण) |
| --- | --- |
| FII | −₹5,000 करोड़ |
| DII | +₹4,000 करोड़ |
| अन्य सभी (संतुलन के रूप में अनुमानित) | +₹1,000 करोड़ |
| कुल | 0 |

तालिका यह नहीं बताती कि किसी ने सौदा क्यों किया।

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="प्रत्येक सौदे के दो पहलू: शुद्ध संस्थागत प्रवाह (उदाहरणात्मक दिन)">
  <title>प्रत्येक सौदे के दो पहलू: शुद्ध संस्थागत प्रवाह (उदाहरणात्मक दिन)</title>
  <desc>एक प्रतिभागी द्वारा बेचा गया प्रत्येक रुपया दूसरे द्वारा खरीदा जाता है। शुद्ध प्रवाह विभिन्न श्रेणियों के बीच मेल खाते सौदों को दर्शाता है, बाज़ार की दिशा या कारणों को नहीं।</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="reading-fii-dii-sip-flows-hi__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="reading-fii-dii-sip-flows-hi__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="reading-fii-dii-sip-flows-hi__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="reading-fii-dii-sip-flows-hi__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="reading-fii-dii-sip-flows-hi__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="reading-fii-dii-sip-flows-hi__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#reading-fii-dii-sip-flows-hi__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#reading-fii-dii-sip-flows-hi__blurShadow)"/>
  </g>

  <g id="reading-fii-dii-sip-flows-hi__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">प्रत्येक सौदे के दो पहलू: शुद्ध संस्थागत प्रवाह (उदाहरणात्मक दिन)</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="447" y="762" width="198" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="546" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">-5000</text><text x="546" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">FII (विदेशी)</text></g><g><rect x="861" y="370" width="198" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="960" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">4000</text><text x="960" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">DII (घरेलू)</text></g><g><rect x="1274" y="685" width="198" height="105" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.25s;"/><text x="1373" y="665" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.50s;">1000</text><text x="1373" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">अन्य (व्यक्तिगत/स्वयं)</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">एक प्रतिभागी द्वारा बेचा गया प्रत्येक रुपया दूसरे द्वारा खरीदा जाता है। शुद्ध प्रवाह विभिन्न श्रेणियों के बीच मेल खाते सौदों को दर्शाता है, बाज़ार की दिशा या कारणों को नहीं।</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## दो वास्तविक अवधियाँ

8 दिसंबर 2026 को NSE, BSE और MSEI के सौदों की NSE विवरणी में FII ने लगभग ₹10,230 करोड़ की शुद्ध बिकवाली और DII ने लगभग ₹14,879 करोड़ की शुद्ध खरीद दिखाई। इससे अन्य सभी की शुद्ध बिकवाली लगभग ₹4,650 करोड़ बैठती है। उस दिन निफ्टी 50 +0.05% ऊपर बंद हुआ।

नवंबर 2026 में NSE के दैनिक आँकड़े जोड़ने वाले स्रोतों, जैसे [Ansaar](https://www.ansaar.in/equities/fii-dii-data/2026-11), के अनुसार FII ने लगभग ₹1.36 लाख करोड़ की शुद्ध खरीद और DII ने लगभग ₹58,000 करोड़ की शुद्ध बिकवाली की। उस महीने निफ्टी 50 लगभग 13% चढ़ा।

**8 दिसंबर को FII ने बेचा और निफ्टी चढ़ा। नवंबर में FII ने खरीदा और निफ्टी चढ़ा।** एक ही आँकड़ा श्रृंखला ने एक दिन बिकवाली के साथ बढ़त और दूसरे अवसर पर खरीद के साथ बढ़त दिखाई। कोई भी जोड़ी कारण नहीं बताती।

2026 में अब तक उन्हीं दैनिक आँकड़ों को जोड़ने वाले स्रोत FII की लगभग ₹3.2 लाख करोड़ की शुद्ध बिकवाली और DII की लगभग ₹6.65 लाख करोड़ की शुद्ध खरीद दिखाते हैं। वर्ष के लिए निफ्टी 50 लगभग समतल है, 2025 के बंद स्तर से लगभग 0.6% नीचे। यह केवल विवरण है।

---

## एक संख्या, विपरीत कहानियाँ

**वही प्रवाह दो विपरीत व्याख्याओं को सहारा देता है, और संख्या उनमें से एक नहीं चुन सकती।**

| प्रवाह | एक व्याख्या | विपरीत व्याख्या |
| --- | --- | --- |
| FII शुद्ध बिकवाली | उन्हें भारत पर भरोसा घट रहा है। | वे लाभ ले रहे हैं, देशों के बीच पुनर्संतुलन कर रहे हैं, या विदेश में निकासी पूरी कर रहे हैं। |
| DII शुद्ध खरीद | घरेलू निवेशकों को मूल्य दिख रहा है। | बाज़ार के दृष्टिकोण से अलग SIP का पैसा नियमित आ रहा है। |

किसी दिन कोई भी व्याख्या ठीक हो सकती है। आँकड़े नहीं बता सकते कौन-सी, क्योंकि वे केवल क्रिया दर्ज करते हैं, कारण नहीं।

**प्रवाह कार्य-कारण भी सिद्ध नहीं करते।** मूल्य तब बनते हैं जब खरीदार और विक्रेता सहमत हों, और वही मूल्य चाल नए सौदे जगा सकती है, जैसे गिरावट के बाद बिकवाली। इसलिए बिकवाली गिरावट के बाद भी आ सकती है और पहले भी। अकेले आँकड़े क्रम नहीं दिखाते।

---

## SIP प्रवाह एक अलग श्रृंखला है

**SIP आँकड़ा हर महीने म्यूचुअल फंडों में आने वाला धन है, किसी एक दिन खरीदे गए शेयर नहीं।** यहाँ पुष्टि किया गया नवीनतम AMFI आँकड़ा [नवंबर 2025 के लिए ₹29,445 करोड़](https://economictimes.indiatimes.com/mf/mf-news/equity-mutual-funds-log-57th-straight-month-of-inflows-aum-rises-1-4-to-rs-35-66-lakh-crore-in-november-amfi/printarticle/125930083.cms) है।

फंड प्रबंधक निश्चित करते हैं कि उस धन से कब और क्या खरीदना है। SIP आँकड़ा मासिक है, और DII खरीद दैनिक। दोनों जुड़े हैं, पर एक ही श्रृंखला नहीं हैं। बड़ा SIP महीना यह नहीं बताता कि कौन-से शेयर कब खरीदे गए।

---

## किसी प्रवाह संख्या को उद्धृत करने से पहले

1. आँकड़ा समूह और उसका स्रोत बताएँ।
2. खंड (नकद बाज़ार, डेरिवेटिव नहीं), शामिल एक्सचेंज और अवधि बताएँ।
3. बताएँ कि यह अनंतिम (प्रोविजनल) है या अंतिम।
4. केवल बताएँ कि क्या हुआ, और "क्योंकि" छोड़ दें।

**अलग संकलन एक ही दिन के लिए अलग संख्या दे सकते हैं।** NSE की अपनी विवरणी 8 दिसंबर को दो ढंग से दिखाती है: सभी एक्सचेंज मिलाकर (FII −₹10,230 करोड़) और केवल NSE पर (FII −₹9,449 करोड़)। 30 नवंबर 2026 को एक स्रोत ने NSE के अनंतिम आँकड़ों से FII शुद्ध खरीद लगभग ₹6,305 करोड़ दिखाई, जबकि [Moneycontrol की FII इक्विटी तालिका](https://www.moneycontrol.com/markets/fii-dii-data/fii-sebi/) ने लगभग ₹10,146 करोड़ दिखाए। दोनों अपने-अपने पैमाने पर ठीक हो सकते हैं। पहला कदम यही है कि आप बताएँ किस स्रोत को उद्धृत कर रहे हैं।

---

## ईशा के चाचा पर वापसी

ईशा चाचा को संख्याएँ दिखाती है। एक दिन FII ने बेचा और निफ्टी हल्का चढ़ा। वे कहते हैं, "तो आँकड़े दिखाते हैं कि क्या हुआ, यह नहीं कि क्यों हुआ।"

---

## जिज्ञासु पाठकों के लिए

शुद्ध प्रवाह = कुल खरीद − कुल बिक्री। किसी सौदे के समूह में सभी प्रतिभागियों का शुद्ध प्रवाह जोड़कर शून्य होता है, इसलिए किसी एक समूह की शुद्ध खरीद शेष सभी की शुद्ध बिक्री के बराबर होती है।

---

## याद रखने योग्य एक प्रश्न

*जब मैं दैनिक FII या DII प्रवाह की सुर्खी पढ़ता हूँ, तो क्या मैं वास्तव में हुई घटना देख रहा हूँ, या किसी के अनुमानित 'क्योंकि' को?*

**सीधी बात:** दैनिक प्रवाह आँकड़े किसी खंड में किसने खरीदा और बेचा यह दर्ज करते हैं; वे न तो कारण बता सकते हैं और न आगे मूल्यों की दिशा।

**टर्मिनल पर देखें:** [पिछले प्रतिफल](/#returnsGrid)

---

*यह मार्गदर्शिका केवल सामान्य शैक्षिक उद्देश्य के लिए है। जहाँ उदाहरण लिखा है वहाँ काल्पनिक संख्याएँ हैं, और वास्तविक संख्याएँ पिछले दिनों का वर्णन करती हैं। यहाँ कुछ भी बाज़ार की भविष्यवाणी या व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।*

### आगे पढ़ें

- **संबंधित मार्गदर्शिकाएँ:** [समतल सूचकांक, सक्रिय बाज़ार](/hi/guides/flat-index-active-market/) · [ऐतिहासिक सीमाएँ को भविष्यवाणी बनाए बिना कैसे पढ़ें](/hi/guides/reading-historical-ranges/)
- **शब्दकोश पद:** [FII / FPI](/hi/glossary/#fii) · [DII](/hi/glossary/#dii) · [SIP](/hi/glossary/#sip)
