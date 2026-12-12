---
title: "प्रतिफल कैसे पढ़ें: पूर्ण प्रतिफल, CAGR और XIRR"
slug: "absolute-cagr-xirr"
description: "एक ही रुपये के परिणाम को पूर्ण प्रतिफल, CAGR या XIRR के रूप में क्यों कहा जाता है, और अपने निवेश के ढंग के अनुसार सही माप कैसे चुनें।"
canonical: "https://markets.fundyourfreedom.in/hi/guides/absolute-cagr-xirr/"
lang: "hi"
track: "Foundations"
terminal_section: "पिछले प्रतिफल"
terminal_anchor: "/#returnsGrid"
last_reviewed: "2026-12-09"
domain: "markets"
level: "core"
prerequisites: ["percent-percentage-points-basis-points", "simple-vs-compound-interest", "time-value-of-money"]
also_covers: ["Point-to-Point Return vs Annualised Return", "SIP Return Calculation (XIRR)", "Compounded Annual Growth Rate"]
---

# प्रतिफल कैसे पढ़ें: पूर्ण प्रतिफल, CAGR और XIRR

*इस मार्गदर्शिका को पढ़ने के बाद आप जान जाएँगे कि आपकी स्थिति में कौन-सी प्रतिफल संख्या ठीक बैठती है, और कब कोई प्रतिशत चुपचाप समय को छोड़ देता है।*

एक पारिवारिक समारोह में मीरा का चचेरा भाई कहता है, "मेरा पैसा सात वर्ष में दोगुना हो गया।" उसकी सहेली कहती है, "मुझे 12% मिला।" उसके चाचा जोड़ते हैं, "मैंने चार वर्ष तक हर वर्ष ₹50,000 लगाए, और आठवें वर्ष तक मेरा पैसा दोगुना हो गया।" मीरा तीनों की बात सुनकर सिर हिलाती है, पर बता नहीं पाती कि किसका परिणाम सबसे उत्तम रहा। क्या वे एक ही चीज़ की बात कर रहे हैं?

नहीं, और अंतर समय का है।

---

## एक परिणाम के तीन पैमाने

**प्रतिफल को तीन ढंग से मापा जा सकता है, और हर एक अलग प्रश्न का उत्तर देता है।**

- **पूर्ण प्रतिफल (Absolute return)** आरंभ से अंत तक का कुल बदलाव है। ₹1,00,000 का ₹2,00,000 बनना +100% है।
- **[CAGR](/hi/glossary/#cagr)** (चक्रवृद्धि वार्षिक वृद्धि दर) वह स्थिर वार्षिक दर है जो वही परिणाम देगी। यह बताता है: "प्रति वर्ष यह कितनी गति से बढ़ा?"
- **[XIRR](/hi/glossary/#xirr)** वह वार्षिक दर है जब पैसा अलग-अलग दिनांक पर भीतर आए या बाहर जाए। यह CAGR जैसा ही प्रश्न पूछता है, पर अलग-अलग तिथियों के लिए।

पूर्ण प्रतिफल दूरी गिनता है। CAGR और XIRR घड़ी भी देखते हैं।

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="प्रतिफल के सही पैमाने का चयन">
  <title>प्रतिफल के सही पैमाने का चयन</title>
  <desc>निवेश अवधि और नकदी प्रवाह के समय के आधार पर सही प्रतिफल पैमाने का चयन।</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="absolute-cagr-xirr-hi__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="absolute-cagr-xirr-hi__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#3730A3" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#3730A3" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="absolute-cagr-xirr-hi__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="absolute-cagr-xirr-hi__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="absolute-cagr-xirr-hi__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="absolute-cagr-xirr-hi__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#absolute-cagr-xirr-hi__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#absolute-cagr-xirr-hi__blurShadow)"/>
  </g>

  <g id="absolute-cagr-xirr-hi__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="172" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">प्रतिफल के सही पैमाने का चयन</text>
    <text x="960" y="226" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.40s;"><rect x="200" y="300" width="480" height="560" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><circle cx="440" cy="362" r="32" fill="#0F766E"/><text x="440" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">1</text><text x="440" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">एकमुश्त प्रवाह (1</text><text x="440" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">वर्ष से कम)</text><text x="440" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">पूर्ण प्रतिफल (Absolute</text><text x="440" y="577" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">Return)</text></g><line x1="686" y1="580" x2="714" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.60s;"/><polygon points="714,580 702,571 702,589" fill="#64748B" class="svga-late" style="animation-delay:0.60s;"/><g class="svga-btn" style="animation-delay:0.75s;"><rect x="720" y="300" width="480" height="560" rx="24" fill="#FBF8F3" stroke="#3730A3" stroke-width="3"/><circle cx="960" cy="362" r="32" fill="#3730A3"/><text x="960" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">2</text><text x="960" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">एकमुश्त प्रवाह (1</text><text x="960" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">वर्ष या अधिक)</text><text x="960" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">CAGR</text></g><line x1="1206" y1="580" x2="1234" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.95s;"/><polygon points="1234,580 1222,571 1222,589" fill="#64748B" class="svga-late" style="animation-delay:0.95s;"/><g class="svga-btn" style="animation-delay:1.10s;"><rect x="1240" y="300" width="480" height="560" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><circle cx="1480" cy="362" r="32" fill="#C2410C"/><text x="1480" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">3</text><text x="1480" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">अनेक नकदी प्रवाह</text><text x="1480" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">(SIP / किस्तें)</text><text x="1480" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">XIRR</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">निवेश अवधि और नकदी प्रवाह के समय के आधार पर सही प्रतिफल पैमाने का चयन।</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## एक एकमुश्त राशि

**मीरा के चचेरे भाई ने एक बार ₹1,00,000 लगाए, और वे सात वर्ष में ₹2,00,000 हो गए।** पूर्ण रूप में यह +100% है, पर प्रति वर्ष केवल लगभग **10.4%** है।

*जिज्ञासु पाठकों के लिए: सूत्र है (अंतिम मूल्य ÷ आरंभिक मूल्य) की घात (1 ÷ वर्ष), घटा 1। यहाँ 2 की घात 1/7, घटा 1, लगभग 0.104 आता है।*

एक सरल उपाय **72 का नियम** है: दोगुना होने के वर्षों का अनुमान लगाने के लिए 72 को वार्षिक दर से भाग दें। 72 ÷ 10.4 लगभग 7 है, और 12% वार्षिक दर लगभग छह वर्ष में पैसा दोगुना करती है। यह मोटा अनुमान है, जो लगभग 6% से 12% की दरों पर सबसे ठीक बैठता है।

इसलिए सहेली का "12%" तब तक अधूरा है जब तक समय ज्ञात न हो। यदि यह 12% प्रति वर्ष था, तो यह चचेरे भाई के 10.4% से तेज़ है। यदि यह कुल मिलाकर 12% था, तो बहुत धीमा है।

---

## समय के साथ लगाया गया पैसा

**चाचा का पैसा चार वर्षों में धीरे-धीरे लगा, इसलिए कोई एक आरंभिक दिनांक नहीं है।** मान लीजिए उन्होंने पहले से चौथे वर्ष के आरंभ में ₹50,000 प्रत्येक वर्ष लगाए, अर्थात कुल ₹2,00,000। आठवें वर्ष के अंत में यह ₹4,00,000 हो गया (*केवल उदाहरण; शुल्क और कर नहीं जोड़े गए*)। पूर्ण रूप में यह भी +100% है, पूरी तरह चचेरे भाई जैसा।

सीधा CAGR कहेगा 2 की घात 1/8 घटा 1, अर्थात लगभग **9.1%**। पर यह मान लेता है कि पूरा ₹2,00,000 आठ वर्ष तक लगा रहा। अंतिम ₹50,000 केवल पाँच वर्ष लगा था। XIRR हर किस्त को उसकी अपनी घड़ी देता है, और लगभग **11.1% वार्षिक** दिखाता है।

अतः चाचा का पैसा दोगुना होने में अधिक समय लगा, फिर भी वह प्रति वर्ष चचेरे भाई के 10.4% से अधिक गति से बढ़ा। स्प्रेडशीट में XIRR सूत्र यह अपने-आप कर देता है: आप हर दिनांक और राशि लिख देते हैं।

एक वर्ष या अधिक समय तक रखी एकमुश्त राशि के लिए **CAGR और XIRR एक ही उत्तर देते हैं**। XIRR बस अनेक तिथियों के लिए CAGR का विस्तार है।

| आपका पैसा कैसे लगा... | उपयुक्त पैमाना |
| --- | --- |
| एक बार, एक वर्ष से कम समय के लिए | पूर्ण प्रतिफल |
| एक बार, एक वर्ष या अधिक के लिए | CAGR |
| कई किस्तों में या निकासी के साथ | XIRR |

---

## यह कहाँ भ्रमित कर सकता है

**हर संख्या की अपनी सीमाएँ हैं।**

- **CAGR मार्ग के उतार-चढ़ाव छिपा देता है।** कोई सूचकांक +28% चढ़े, −12% गिरे, 0% स्थिर रहे, +25% चढ़े और +14.4% चढ़े, फिर भी पाँच वर्ष में सीधा 10% CAGR दिखा सकता है (*काल्पनिक संख्याएँ*)। यह संख्या बताती है कि यात्रा कहाँ समाप्त हुई, यह नहीं कि मार्ग कितना ऊबड़-खाबड़ था।
- **छोटी अवधि को वार्षिक बनाने से आँकड़ा बढ़-चढ़कर दिखता है।** 30 दिनों की 5% बढ़त को पूरे वर्ष तक खींचने पर लगभग 81% "वार्षिक" दिखता है। वास्तव में किसी ने पूरे वर्ष इतना नहीं कमाया, इसलिए एक वर्ष से कम अवधि के लिए पूर्ण प्रतिफल ही देखें।

---

## छिपी हुई परत

**XIRR निवेश के साथ-साथ *आपके* समय को भी मापता है।** दो लोग एक ही शेयर रखें और फिर भी अलग XIRR पाएँ, क्योंकि एक ने गिरावट से ठीक पहले और दूसरे ने बढ़त से ठीक पहले अतिरिक्त राशि लगाई।

साथ ही, इनमें से कोई संख्या कर, शुल्क या महँगाई नहीं घटाती जब तक स्रोत स्पष्ट न कहे, इसलिए खर्च से पहले का "10.4%" आपकी जेब में आया 10.4% नहीं होता।

---

## समारोह में वापसी

मीरा अपने चचेरे भाई से कहती है: "सात वर्ष में दोगुना — यह लगभग 10.4% वार्षिक है।" वह सहेली से पूछती है: "क्या यह 12% प्रति वर्ष है, या कुल मिलाकर 12%?"

सहेली रुकती है। "उत्तम प्रश्न है। मुझे विवरण देखना होगा।" अंतर बड़ा है: 12% वार्षिक लगभग छह वर्ष में पैसा दोगुना करता है, जबकि कुल 12% ₹1,00,000 को केवल ₹1,12,000 बनाता है।

फिर मीरा चाचा से पूछती है: "क्या सारा पैसा एक साथ लगा था?" वे कहते हैं, "चार वर्षों में।" मीरा मुस्कराती है: "तब आपकी वार्षिक दर लगभग 11% के पास है, जो केवल 'दोगुना' सुनने से कहीं अधिक स्पष्ट है।"

---

## याद रखने योग्य एक प्रश्न

*जब कोई प्रतिफल बताए, तो क्या उसने यह भी बताया कि पैसा कितने समय तक लगा रहा और एक साथ लगा या किस्तों में?*

**सीधी बात:** पूर्ण प्रतिफल, CAGR और XIRR बताते हैं कि पहले क्या हो चुका है। वे यह नहीं बता सकते कि आगे प्रतिफल क्या होगा, या वह आपके लक्ष्यों के लिए पर्याप्त था या नहीं।

**टर्मिनल पर देखें:** [पिछले प्रतिफल](/#returnsGrid)

---

*यह मार्गदर्शिका केवल सामान्य शैक्षिक उद्देश्य के लिए है। यह बताती है कि प्रतिफल के माप कैसे निकाले जाते हैं और यह व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।*

### आगे पढ़ें

- **संबंधित मार्गदर्शिकाएँ:** [रोलिंग रिटर्न और SIP XIRR पूरी चित्र क्यों दिखाते हैं](/hi/guides/rolling-returns-and-sip-xirr/) · [वास्तविक प्रतिफल: महँगाई ₹1 लाख के साथ क्या करती है](/hi/guides/real-returns-inflation/)
- **शब्दकोश पद:** [पूर्ण प्रतिफल](/hi/glossary/#absolute-return) · [CAGR](/hi/glossary/#cagr) · [XIRR](/hi/glossary/#xirr)

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/absolute-cagr-xirr.hi.svg" alt="निवेश अवधि और नकदी प्रवाह के समय के आधार पर पूर्ण प्रतिफल, CAGR और XIRR का चयन।" loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>नकदी प्रवाह और समय अवधि के आधार पर सही पैमाना चुनें</figcaption>
</figure>
