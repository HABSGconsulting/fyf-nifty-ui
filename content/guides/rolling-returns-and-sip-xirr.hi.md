---
title: "रोलिंग रिटर्न और SIP XIRR पूरी चित्र क्यों दिखाते हैं"
slug: "rolling-returns-and-sip-xirr"
description: "एक आरंभिक दिनांक कैसे भ्रमित कर सकता है, रोलिंग रिटर्न परिणामों का पूरा विस्तार कैसे दिखाते हैं, और एकमुश्त व मासिक निवेश एक ही मार्ग पर अलग कैसे बर्ताव करते हैं।"
canonical: "https://markets.fundyourfreedom.in/hi/guides/rolling-returns-and-sip-xirr/"
lang: "hi"
track: "Returns & Compounding"
terminal_section: "रोलिंग रिटर्न"
terminal_anchor: "/#rollingSection"
last_reviewed: "2026-12-09"
domain: "markets"
level: "applied"
prerequisites: ["time-value-of-money", "percentiles-quartiles-ranges", "samples-windows-overlap", "sip-mechanics"]
also_covers: ["Start-Date Luck in Investing", "Consistency of Returns Over Time", "Rolling SIP Performance"]
---

# रोलिंग रिटर्न और SIP XIRR पूरी चित्र क्यों दिखाते हैं

*इस मार्गदर्शिका को पढ़ने के बाद आप जान जाएँगे कि एक आरंभिक दिनांक कैसे भ्रमित कर सकता है, रोलिंग रिटर्न परिणामों का पूरा विस्तार कैसे दिखाते हैं, और एकमुश्त व मासिक निवेश में क्या अंतर है।*

निखिल कहता है, "निफ्टी में पाँच वर्षों ने मुझे 13% प्रति वर्ष दिया।" उसकी मित्र पूजा कहती है, "मुझे 4% मिला।" दोनों ने पाँच वर्षों तक एक ही सूचकांक देखा, पर उनके आरंभिक दिनांक अलग थे (*काल्पनिक संख्याएँ*)।

दोनों ठीक कह रहे हैं। आरंभिक दिनांक ने उत्तर बदल दिया।

---

## आरंभिक दिनांक का संयोग

**पॉइंट-टू-पॉइंट प्रतिफल दो तिथियों पर निर्भर करता है: कब आरंभ किया और कब रोका।** किसी भी एक दिनांक को खिसकाएँ, तो उत्तर बदल जाता है। एक पाँच-वर्षीय अवधि दिखाने वाला चार्ट अनेक संभावित परिणामों में से केवल एक परिणाम दिखा रहा होता है।

केवल तिथियों के संयोग से वह परिणाम सामान्य से उत्तम या कमजोर दिख सकता है। यही आरंभिक दिनांक का संयोग है। एकल अवधि फिर भी उपयोगी है, पर वह एक उत्तर है, पूरी चित्र नहीं।

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="एकमुश्त बनाम मासिक SIP (5-वर्षीय चाल)">
  <title>एकमुश्त बनाम मासिक SIP (5-वर्षीय चाल)</title>
  <desc>बाजार की चाल परिणाम कैसे बदलती है: गिरावट के बाद सुधार मासिक SIP को रुपये की औसत लागत से लाभ देता है, जबकि सतत बढ़त एकमुश्त निवेश के अधिक अनुकूल रहती है।</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="rolling-returns-and-sip-xirr-hi__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="rolling-returns-and-sip-xirr-hi__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="rolling-returns-and-sip-xirr-hi__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="rolling-returns-and-sip-xirr-hi__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="rolling-returns-and-sip-xirr-hi__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="rolling-returns-and-sip-xirr-hi__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#rolling-returns-and-sip-xirr-hi__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#rolling-returns-and-sip-xirr-hi__blurShadow)"/>
  </g>

  <g id="rolling-returns-and-sip-xirr-hi__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">एकमुश्त बनाम मासिक SIP (5-वर्षीय चाल)</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="421" y="601" width="148" height="189" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="495" y="581" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">5.4</text><text x="495" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">पथ A (गिरावट व सुधार): एकमुश्त</text></g><g><rect x="731" y="370" width="148" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="805" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">12</text><text x="805" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">पथ A (गिरावट व सुधार): SIP XIRR</text></g><g><rect x="1041" y="601" width="148" height="189" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.25s;"/><text x="1115" y="581" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.50s;">5.4</text><text x="1115" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">पथ B (सतत बढ़त): एकमुश्त</text></g><g><rect x="1351" y="608" width="148" height="182" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.60s;"/><text x="1425" y="588" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.85s;">5.2</text><text x="1425" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">पथ B (सतत बढ़त): SIP XIRR</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">बाजार की चाल परिणाम कैसे बदलती है: गिरावट के बाद सुधार मासिक SIP को रुपये की औसत लागत से लाभ देता है, जबकि सतत बढ़त एकमुश्त निवेश के अधिक अनुकूल रहती है।</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## रोलिंग रिटर्न

**रोलिंग रिटर्न अवधि की खिड़की को आगे खिसकाता है और हर बार उत्तर दर्ज करता है।** हर महीने से आरंभ होने वाली हर संभावित पाँच-वर्षीय अवधि लें और हर एक का वार्षिक प्रतिफल निकालें। एक के स्थान पर आपको अनेक उत्तर मिलते हैं।

फिर आप विस्तार पढ़ते हैं: **न्यूनतम** (सबसे कमजोर अवधि), **मध्यिका/मीडियन** (बीच का परिणाम) और **अधिकतम** (सबसे ऊँचा)। न्यूनतम और अधिकतम के बीच बड़ा अंतर बताता है कि आरंभिक दिनांक का प्रभाव बड़ा था।

यहाँ मूल्य सूचकांक पर 120 रोलिंग पाँच-वर्षीय अवधियों का एक काल्पनिक इतिहास है (*केवल उदाहरण के लिए*):

| माप | वार्षिक प्रतिफल |
| --- | --- |
| न्यूनतम | −2% |
| मध्यिका (मीडियन) | 10% |
| अधिकतम | 22% |

मध्यिका बताती है कि एक सामान्य अवधि ने क्या दिया। न्यूनतम और अधिकतम बताते हैं कि आरंभिक दिनांक आपको दोनों ओर कितना दूर ले जा सकता था। निखिल का 13% और पूजा का 4% इसी सीमाएँ के दो बिंदु हैं।

**कितना इतिहास चाहिए?** 120 मासिक आरंभिक तिथियाँ 10 वर्ष लेती हैं, और हर अवधि फिर पाँच वर्ष और चलती है। इसलिए 120 अवधियों के लिए लगभग 15 वर्ष के आँकड़े चाहिए। पाँच वर्ष के आँकड़े केवल एक अवधि देते हैं।

मूल्य सूचकांक लाभांश छोड़ देता है। टोटल रिटर्न संस्करण ऊपर रहेगा; देखें [प्राइस इंडेक्स बनाम TRI मार्गदर्शिका](/hi/guides/price-index-vs-tri-dividend-yield/)।

---

## एकमुश्त बनाम मासिक निवेश

**एकमुश्त निवेश सारा पैसा पहले दिन लगा देता है। मासिक SIP हर महीने एक निश्चित राशि लगाता है।** मासिक निवेश को [XIRR](/hi/glossary/#xirr) से मापा जाता है, क्योंकि हर किस्त अलग समय तक बाज़ार में रहती है।

**रोलिंग SIP XIRR इसे हर आरंभिक महीने के लिए दोहराता है।** एक आरंभिक महीना चुनें, पाँच वर्ष तक हर महीने समान राशि लगाएँ और XIRR निकालें। फिर अगले महीने से यही दोहराएँ। आपको हर आरंभिक महीने का एक XIRR सीमा मिलता है।

दोनों विधियाँ मार्ग के प्रति अलग बर्ताव करती हैं। यहाँ दो काल्पनिक पाँच-वर्षीय मार्ग हैं (*केवल उदाहरण के लिए*)। सूचकांक स्तर हर वर्ष के अंत में दिखाया गया है। SIP हर महीने के आरंभ में ₹1,000 है, कुल ₹60,000।

| वर्ष | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| मार्ग A: गिरावट, फिर सुधार | 100 | 90 | 80 | 95 | 110 | 130 |
| मार्ग B: स्थिर बढ़त | 100 | 106 | 112 | 118 | 124 | 130 |

| मार्ग | एकमुश्त (वार्षिक) | मासिक निवेश (XIRR) |
| --- | --- | --- |
| A: गिरावट, फिर सुधार | लगभग 5.4% | लगभग 12.0% |
| B: स्थिर बढ़त | लगभग 5.4% | लगभग 5.2% |

दोनों मार्ग 30% ऊपर समाप्त होते हैं। मार्ग A पर मासिक किस्तें निचले स्तरों पर अधिक इकाइयाँ खरीदती हैं, इसलिए XIRR ऊँचा है। मार्ग B पर बाद की किस्तें ऊँचे स्तर पर खरीदती हैं और बढ़ने के लिए कम समय पाती हैं, इसलिए एकमुश्त थोड़ा आगे रहता है। सामान्य रूप से कोई एक सदैव ऊपर नहीं रहता; दोनों परिणाम के अलग आकार देते हैं।

---

## यह कहाँ भ्रमित कर सकता है

**रोलिंग सीमाएँ इतिहास हैं, भविष्यवाणी नहीं।** न्यूनतम, मध्यिका और अधिकतम उस नमूने का वर्णन करते हैं जिसे आपने मापा। भविष्य की अवधि इनसे बाहर भी जा सकती है।

**अतिव्यापी (ओवरलैपिंग) अवधियाँ स्वतंत्र नहीं होतीं।** लगातार पाँच-वर्षीय अवधियाँ 60 में से 59 महीने साझा करती हैं, इसलिए 120 अवधियों का अर्थ 120 अलग अनुभव नहीं है। बीस वर्षों के इतिहास में केवल लगभग चार अलग पाँच-वर्षीय खंड आते हैं।

**नमूना उत्तर निश्चित करता है।** कौन-सा सूचकांक है, लाभांश जुड़ा है या नहीं, और कौन-सी तिथियाँ ली गईं — सब सीमाएँ को बदलते हैं। शांत युग का सीमा अस्थिर युग के बारे में बहुत कम बताता है।

**मध्यिका कोई वचन नहीं है।** आधी अवधियाँ उससे नीचे थीं, और न्यूनतम याद दिलाता है कि प्रतिकूल आरंभिक दिनांक भी आ सकता है।

---

## अवधि बढ़ने से सीमा कैसे संकरा होता है

**अवधि लंबी होने पर वार्षिक प्रतिफलों का फैलाव प्रायः संकरा होता है।** एक-वर्षीय अवधि अपने सर्वोत्तम और सबसे कमजोर के बीच बहुत झूल सकती है। दस-वर्षीय अवधि अधिक उतार-चढ़ाव को औसत करती है, इसलिए न्यूनतम और अधिकतम पास रहते हैं। यह बीती अवधियों का वर्णन है; यह नहीं कहता कि भविष्य की कोई अवधि क्या देगी।

---

## निखिल और पूजा पर वापसी

पूजा तालिका देखती है। "तो 13% और 4% दोनों इसी सीमाएँ के भीतर हैं।" निखिल सिर हिलाता है। "और मध्यिका बीच में है।"

पूजा कहती है, "अगली बार जब कोई एक चार्ट दिखाएगा, तो मैं पूछूँगी कि दूसरी आरंभिक तिथियों ने क्या दिया।"

---

## याद रखने योग्य एक प्रश्न

*यदि मैंने एक वर्ष पहले या बाद में आरंभ किया होता, तो यह उत्तर कितना बदल जाता?*

**सीधी बात:** रोलिंग सीमा बताता है कि पिछली अवधियों ने क्या दिया। यह यह नहीं बता सकता कि आप किस अवधि से गुज़रेंगे, या भविष्य इसके भीतर रहेगा या नहीं।

**टर्मिनल पर देखें:** [रोलिंग रिटर्न](/#rollingSection)

---

*यह मार्गदर्शिका केवल सामान्य शैक्षिक उद्देश्य के लिए है। यह बताती है कि प्रतिफल के सीमाएँ कैसे मापे जाते हैं और व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।*

### आगे पढ़ें

- **संबंधित मार्गदर्शिकाएँ:** [प्रतिफल कैसे पढ़ें: पूर्ण प्रतिफल, CAGR और XIRR](/hi/guides/absolute-cagr-xirr/) · [प्राइस इंडेक्स बनाम टोटल रिटर्न (TRI) और डिविडेंड यील्ड के जाल](/hi/guides/price-index-vs-tri-dividend-yield/) · [वास्तविक प्रतिफल: महँगाई ₹1 लाख के साथ क्या करती है](/hi/guides/real-returns-inflation/)
- **शब्दकोश पद:** [रोलिंग रिटर्न](/hi/glossary/#rolling-returns) · [XIRR](/hi/glossary/#xirr) · [SIP](/hi/glossary/#sip)
