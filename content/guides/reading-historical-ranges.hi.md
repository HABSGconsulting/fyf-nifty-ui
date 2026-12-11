---
title: "ऐतिहासिक सीमाएँ को भविष्यवाणी बनाए बिना कैसे पढ़ें"
slug: "reading-historical-ranges"
description: "'निफ्टी 12–15% वार्षिक देता है' जैसा कथन क्या बता सकता है और क्या नहीं, और नमूने के आकार के साथ पिछले प्रतिफलों का सीमा कैसे पढ़ें।"
canonical: "https://markets.fundyourfreedom.in/hi/guides/reading-historical-ranges/"
lang: "hi"
track: "Returns & Compounding"
terminal_section: "समान अवस्थाओं के बाद पिछले सीमाएँ"
terminal_anchor: "/#implicationsRow"
last_reviewed: "2026-12-09"
domain: "markets"
level: "applied"
prerequisites: ["average-median-mode", "probability-plain-words", "percentiles-quartiles-ranges", "samples-windows-overlap"]
also_covers: ["Quartiles & Historical Return Bands", "Overlapping Return Windows", "History as Description Not Forecast"]
---

# ऐतिहासिक सीमाएँ को भविष्यवाणी बनाए बिना कैसे पढ़ें

*इस मार्गदर्शिका को पढ़ने के बाद आप जान जाएँगे कि "निफ्टी 12–15% वार्षिक देता है" जैसा कथन क्या बता सकता है और क्या नहीं, और नमूने के आकार के साथ पिछले प्रतिफलों का सीमा कैसे पढ़ें।*

रोहन जो सीमा बताता है वह इन आँकड़ों की पिछली अवधियों के छोटे भाग में ही आता है। रोहन अपनी चचेरी बहन नेहा से कहता है, "इतिहास दिखाता है कि निफ्टी 12–15% वार्षिक देता है।" वह पूछती है, "कौन-सा इतिहास? कौन-से वर्ष? और उसने वास्तव में कितनी बार ऐसा किया?"

---

## औसत फैलाव को क्यों छिपाते हैं

**औसत एक संख्या बताता है, जबकि इतिहास अनेक परिणाम देता है।** एक लंबा औसत उस वर्ष और दूसरे वर्ष के ठीक बीच बैठ सकता है जहाँ एक ने आधा मूल्य खोया और दूसरे ने लगभग दोगुना किया।

अधिक स्पष्ट सार एक सीमा है। सभी पिछले परिणामों को सबसे कम से सबसे अधिक तक सजाएँ। **मध्यिका (Median)** बीच का परिणाम है। **चतुर्थक (Quartiles)** निचले चौथाई और ऊपरी चौथाई की सीमा बताते हैं। आधे परिणाम उनके बीच बैठते हैं।

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="निफ्टी के ऐतिहासिक रोलिंग दायरे बनाम प्रचलित धारणा">
  <title>निफ्टी के ऐतिहासिक रोलिंग दायरे बनाम प्रचलित धारणा</title>
  <desc>निवेश अवधि लंबी होने के साथ निफ्टी 50 के ऐतिहासिक प्रतिफल की सीमा सिमटती जाती है, जबकि बहुचर्चित 12–15% की सीमा केवल कुछ ही अवधियों में प्राप्त हुई है।</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="reading-historical-ranges-hi__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="reading-historical-ranges-hi__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="reading-historical-ranges-hi__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="reading-historical-ranges-hi__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="reading-historical-ranges-hi__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="reading-historical-ranges-hi__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#reading-historical-ranges-hi__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#reading-historical-ranges-hi__blurShadow)"/>
  </g>

  <g id="reading-historical-ranges-hi__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">निफ्टी के ऐतिहासिक रोलिंग दायरे बनाम प्रचलित धारणा</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="421" y="435" width="148" height="355" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="495" y="415" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">9.9</text><text x="495" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">1-वर्ष की अवधि</text></g><g><rect x="731" y="392" width="148" height="398" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="805" y="372" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">11.1</text><text x="805" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">3-वर्ष की अवधि</text></g><g><rect x="1041" y="370" width="148" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.25s;"/><text x="1115" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.50s;">11.7</text><text x="1115" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">5-वर्ष की अवधि</text></g><g><rect x="1351" y="381" width="148" height="409" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.60s;"/><text x="1425" y="361" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.85s;">11.4</text><text x="1425" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">10-वर्ष की अवधि</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">निवेश अवधि लंबी होने के साथ निफ्टी 50 के ऐतिहासिक प्रतिफल की सीमा सिमटती जाती है, जबकि बहुचर्चित 12–15% की सीमा केवल कुछ ही अवधियों में प्राप्त हुई है।</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## निफ्टी का अतीत क्या दिखाता है

यह तालिका सितंबर 2007 से नवंबर 2026 तक निफ्टी 50 *मूल्य* सूचकांक के माह-अंत बंद स्तरों का उपयोग करती है, जो इस मार्गदर्शिका के पास उपलब्ध इतिहास है। हर "खिड़की" अलग माह-अंत से आरंभ होकर बताए गए वर्षों तक चलती है। प्रतिफल वार्षिक (CAGR) हैं।

| अवधि | गिनी गई खिड़कियाँ | स्वतंत्र अवधियाँ | सबसे कमजोर | निचला चतुर्थक | मध्यिका | ऊपरी चतुर्थक | सर्वोत्तम | 0% से नीचे भाग |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 वर्ष | 219 | 19 | −52.2% | 0.3% | 9.9% | 19.3% | 82.7% | 25% |
| 3 वर्ष | 195 | 6 | −2.1% | 7.3% | 11.1% | 14.8% | 26.4% | 2% |
| 5 वर्ष | 171 | 3 | −1.0% | 8.5% | 11.7% | 13.8% | 22.2% | 1% |
| 10 वर्ष | 111 | 1 | 5.1% | 9.6% | 11.4% | 12.6% | 14.7% | 0% |

सबसे कमजोर 1-वर्षीय अवधि नवंबर 2007 से नवंबर 2008 तक चली (5,762.75 से 2,755.10)। सर्वोत्तम नवंबर 2008 से नवंबर 2009 तक चली (2,755.10 से 5,032.70)।

**1-वर्षीय की केवल 8%, 3-वर्षीय की 21%, 5-वर्षीय की 29% और 10-वर्षीय की 38% खिड़कियाँ 12–15% पट्टी में आईं।** इस पट्टी का निचला सिरा तालिका की हर अवधि की मध्यिका से ऊपर है।

**यह रोहन के कथन की समान तुलना नहीं है।** तालिका लाभांश छोड़ती है, और "12–15%" का कथन टोटल रिटर्न का हो सकता है। ऐसे कथन को टोटल रिटर्न श्रृंखला पर परखें। अंतर के लिए देखें [प्राइस इंडेक्स बनाम टोटल रिटर्न](/hi/guides/price-index-vs-tri-dividend-yield/)।

---

## अतिव्यापी खिड़कियाँ निश्चितता बढ़ाकर दिखाती हैं

**पास-पास की खिड़कियाँ अपने अधिकतर वर्ष साझा करती हैं।** जनवरी 2012 से आरंभ होने वाली 5-वर्षीय अवधि और फरवरी 2012 से आरंभ होने वाली अवधि 60 में से 59 महीने साझा करती हैं। वे दो अलग प्रमाण नहीं हैं।

इसीलिए तालिका में नमूने के दो स्तंभ हैं। 10-वर्षीय पंक्ति में 111 खिड़कियाँ हैं, पर वे सब एक ही 19-वर्षीय इतिहास से आती हैं। बिना दोहराव के केवल एक 10-वर्षीय अवधि बैठती है।

**सरल नियम: खिड़कियाँ नहीं, स्वतंत्र अवधियाँ गिनें।** इतिहास के वर्षों को अवधि की लंबाई से भाग दें। उन्नीस वर्ष के आँकड़ों में लगभग 19 अलग 1-वर्षीय, 6 अलग 3-वर्षीय, 3 अलग 5-वर्षीय और 1 अलग 10-वर्षीय अवधि आती है।

---

## लंबी अवधियाँ संकरी क्यों दिखती हैं

**लंबी अवधियाँ वर्ष-दर-वर्ष के अधिक झूलों को औसत कर देती हैं।** एक ही 10-वर्षीय अवधि में एक अच्छा वर्ष और एक कमजोर वर्ष एक-दूसरे को संतुलित करते हैं। इसलिए पूरी तरह स्वतंत्र अवधियों में भी गणित के कारण सीमा संकरा होता है।

अतः संकरा 10-वर्षीय सीमा (5.1% से 14.7%) स्थिरता का पक्का प्रमाण नहीं है। यह उस औसत प्रभाव और केवल एक स्वतंत्र अवधि से आता है।

---

## सीमा क्या नहीं है

**सीमा अतीत का वर्णन है, भविष्य की अपेक्षा नहीं।** निचला चतुर्थक कोई निचली सीमा नहीं, ऊपरी चतुर्थक कोई लक्ष्य नहीं, और सबसे कमजोर विषय केवल इस नमूने का सबसे कमजोर विषय है।

इस नमूने की अपनी विशेषताएँ हैं। यह 2008 से ठीक पहले आरंभ होता है, इसलिए इसमें 2008 का संकट और 2020 की गिरावट शामिल हैं। निफ्टी 50 की कंपनियाँ भी समय के साथ बदलती हैं, इसलिए इसका इतिहास किसी एकल शेयर या अलग सूचकांक पर लागू होना आवश्यक नहीं।

---

## जिज्ञासु पाठकों के लिए

रोलिंग अवधि का वार्षिक प्रतिफल = (अंत ÷ आरंभ)^(1 ÷ वर्ष) − 1। खिड़कियों की संख्या कुल महीने घटा अवधि की लंबाई है। स्वतंत्र अवधियाँ इतिहास के वर्ष भाग अवधि की लंबाई (नीचे पूर्णांक) हैं। चतुर्थक यहाँ क्रमबद्ध परिणामों के बीच रैखिक अंतर्वेशन से निकले हैं।

---

## रोहन के कथन पर वापसी

नेहा रोहन को तालिका दिखाती है। "5-वर्षीय अवधियों की मध्यिका लगभग 11.7% है, और इस नमूने में केवल तीन स्वतंत्र पाँच-वर्षीय अवधियाँ हैं," वह कहती है। "मैं इसे अतीत के कुछ चरणों का विवरण कहूँगी, वचन नहीं।"

---

## याद रखने योग्य एक प्रश्न

*मैं जो प्रतिफल सीमा देख रहा हूँ, उसके पीछे कितनी अलग और स्वतंत्र अवधियाँ हैं?*

**सीधी बात:** ऐतिहासिक सीमाएँ बताते हैं कि इस सूचकांक के पिछले चरणों में क्या हुआ। वे यह नहीं बता सकते कि अगली अवधि सीमाएँ के किस भाग में आएगी।

**टर्मिनल पर देखें:** [समान अवस्थाओं के बाद पिछले सीमाएँ](/#implicationsRow)

---

*यह मार्गदर्शिका केवल सामान्य शैक्षिक उद्देश्य के लिए है। यह पिछले आँकड़ों का वर्णन करती है और व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।*

### आगे पढ़ें

- **संबंधित मार्गदर्शिकाएँ:** [प्रतिफल कैसे पढ़ें: पूर्ण प्रतिफल, CAGR और XIRR](/hi/guides/absolute-cagr-xirr/) · [शिखर से नीचे के वक्र और वर्ष के भीतर गिरावट](/hi/guides/underwater-curves-intra-year-drawdowns/) · [प्राइस इंडेक्स बनाम टोटल रिटर्न](/hi/guides/price-index-vs-tri-dividend-yield/)
- **शब्दकोश पद:** [CAGR](/hi/glossary/#cagr) · [चतुर्थक](/hi/glossary/#quartile) · [रोलिंग रिटर्न](/hi/glossary/#rolling-returns)
