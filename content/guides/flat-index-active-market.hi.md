---
title: "समतल सूचकांक, सक्रिय बाज़ार"
slug: "flat-index-active-market"
description: "एक समतल निफ्टी के नीचे विपरीत क्षेत्रीय चालें कैसे छिप सकती हैं, और बाज़ार का सार पढ़ते समय 'व्यापकता' (Breadth) का क्या अर्थ होता है।"
canonical: "https://markets.fundyourfreedom.in/hi/guides/flat-index-active-market/"
lang: "hi"
track: "Market Structure"
terminal_section: "सेक्टर पल्स"
terminal_anchor: "/#sectorPanel"
last_reviewed: "2026-12-09"
domain: "markets"
level: "applied"
prerequisites: ["what-is-nifty-50"]
also_covers: ["Sector Rotation Inside NIFTY 50", "Market Breadth vs Index Level", "Index Divergence"]
---

# समतल सूचकांक, सक्रिय बाज़ार

*इस मार्गदर्शिका को पढ़ने के बाद आप जान जाएँगे कि समतल निफ्टी के नीचे विपरीत चालें कैसे छिप सकती हैं, और बाज़ार सार में "व्यापकता" का क्या अर्थ है।*

आरव शाम की सुर्खी देखता है: "निफ्टी समतल बंद हुआ।" उसके चचेरे भाई के पास एक बैंक शेयर है जो उस दिन गिरा। उसके मित्र के पास एक IT शेयर है जो चढ़ा। सूचकांक बहुत कम हिला, फिर भी दोनों शेयर विपरीत दिशाओं में गए।

इस मार्गदर्शिका में **समतल** दिन का अर्थ है कि निफ्टी 50 किसी भी दिशा में 0.25% से कम हिला।

---

## सेक्टर पल्स से आरंभ करें

लाइव टर्मिनल पर [सेक्टर पल्स](/#sectorPanel) खोलकर आज के क्षेत्रों की चाल आमने-सामने देखें।

एक हालिया सत्र यह पैटर्न दिखाता है। 9 दिसंबर 2026 को निफ्टी 50 +0.11% पर बंद हुआ, जो समतल गिना जाता है। इसके भीतर निफ्टी IT ETF लगभग 1.5% चढ़ा और निफ्टी FMCG ETF लगभग 0.9% गिरा। निफ्टी बैंक सूचकांक लगभग 0.2% चढ़ा।

अंतिम आँकड़ा आरव के चचेरे भाई की बात भी समझाता है। जिस दिन क्षेत्रीय सूचकांक थोड़ा चढ़े, उस दिन भी कोई एक बैंक शेयर गिर सकता है, क्योंकि सूचकांक कई शेयरों का औसत है। इनमें से कोई बात किसी शेयर या क्षेत्र पर मत नहीं है।

*स्रोत: बाज़ार आँकड़ा प्रदाता के बंद मूल्य, 9 दिसंबर 2026 को प्राप्त। IT और FMCG आँकड़े क्षेत्रीय सूचकांकों के प्रतिनिधि के रूप में ICICI Prudential ETF का उपयोग करते हैं।*

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="विपरीत क्षेत्रीय चालें कैसे निष्प्रभावी होती हैं">
  <title>विपरीत क्षेत्रीय चालें कैसे निष्प्रभावी होती हैं</title>
  <desc>कैसे विपरीत क्षेत्रीय योगदान एक-दूसरे को संतुलित कर मुख्य सूचकांक को 0.00% पर समतल छोड़ देते हैं।</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="flat-index-active-market-hi__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="flat-index-active-market-hi__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="flat-index-active-market-hi__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="flat-index-active-market-hi__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="flat-index-active-market-hi__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="flat-index-active-market-hi__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#flat-index-active-market-hi__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#flat-index-active-market-hi__blurShadow)"/>
  </g>

  <g id="flat-index-active-market-hi__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">विपरीत क्षेत्रीय चालें कैसे निष्प्रभावी होती हैं</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="421" y="762" width="148" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="495" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">-0.35</text><text x="495" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">बैंकिंग (35% भार, -1.0%)</text></g><g><rect x="731" y="643" width="148" height="147" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="805" y="623" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">0.35</text><text x="805" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">आईटी (20% भार, +1.75%)</text></g><g><rect x="1041" y="762" width="148" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.25s;"/><text x="1115" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.50s;">0</text><text x="1115" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">अन्य क्षेत्र (45% भार, 0.0%)</text></g><g><rect x="1351" y="762" width="148" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.60s;"/><text x="1425" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.85s;">0</text><text x="1425" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">कुल निफ्टी परिवर्तन</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">कैसे विपरीत क्षेत्रीय योगदान एक-दूसरे को संतुलित कर मुख्य सूचकांक को 0.00% पर समतल छोड़ देते हैं।</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## विपरीत चालें कैसे एक-दूसरे को काटती हैं

**सूचकांक अपने घटकों का भारित औसत है, इसलिए एक ओर की बढ़त दूसरी ओर की गिरावट को संतुलित कर सकती है।** हर शेयर की चाल उसके भार के अनुपात में गिनी जाती है। यह भार कैसे बनता है, इसके लिए देखें [निफ्टी 50 वास्तव में क्या है](/hi/guides/what-is-nifty-50/)।

एक काल्पनिक उदाहरण लें। मान लीजिए बैंकिंग शेयरों का समूह सूचकांक का 35% भाग है और 1.0% गिरता है। IT शेयरों का समूह 20% है और 1.75% चढ़ता है। शेष 45% नहीं हिलता।

- बैंक जोड़ते हैं 35% × −1.0% = −0.35 प्रतिशत अंक।
- IT जोड़ता है 20% × +1.75% = +0.35 प्रतिशत अंक।
- शेष शून्य जोड़ता है।

सूचकांक का बदलाव ठीक 0.00% है। दो क्षेत्र खूब हिले, और सुर्खी वाली संख्या शून्य दिखाती है।

---

## क्या समतल दिन अंतर छिपाते हैं?

**समतल दिनों में भी क्षेत्र शांत नहीं थे।** 1 सितंबर से 9 दिसंबर 2026 तक के 67 सत्र देखें। उनमें से 13 दिनों में निफ्टी 50 समतल था। उन 13 में से 4 दिनों में IT और FMCG ETF एक प्रतिशत अंक से अधिक अलग बंद हुए। 13 में से 6 दिनों में वे आधे अंक से अधिक अलग थे।

असमतल दिनों में भी क्षेत्रीय अंतर सामान्य थे: सभी 67 सत्रों में से 36 में दोनों ETF एक अंक से अधिक अलग थे। इसलिए समतल दिन कोई अनोखा दिन नहीं है; वह बस भीतर के अंतर नहीं बताता। यह छोटा नमूना और केवल एक जोड़ी है, इसलिए इसे उदाहरण मानें, पक्की आवृत्ति नहीं।

---

## व्यापकता (Breadth) का अर्थ

**व्यापकता बताती है कि कितने शेयर चढ़े और कितने गिरे, न कि केवल सूचकांक कितना हिला।** उदाहरण के लिए, जिस दिन 50 में से 40 शेयर चढ़ें और जिस दिन कुछ बड़े नाम चढ़ें जबकि अधिकतर गिरें — दोनों दिन सूचकांक एक ही बदलाव दिखा सकता है।

व्यापकता समतल सूचकांक को सक्रिय बाज़ार से जोड़ती है। टर्मिनल पर सेक्टर पल्स दिखाता है कि प्रमुख क्षेत्र कैसे बँटे, जबकि घटक व्यापकता दिखाती है कि कितने शेयरों ने भाग लिया।

---

## तीन बातें जो समतल संख्या छिपाती है

**समतल सूचकांक बस इतना कहता है कि भारित औसत शून्य के पास आया। यह नहीं कहता कि अधिकतर शेयर स्थिर थे।** तीन स्थितियाँ इसे बना सकती हैं:

- विपरीत दिशाओं की बड़ी चालें जो एक-दूसरे को काट दें।
- कुछ भारी शेयर औसत खींचें जबकि अधिकतर दूसरी ओर जाएँ।
- सच्ची व्यापक शांति, जहाँ अधिकतर शेयर बहुत कम हिलें।

तीनों में सुर्खी एक जैसी दिखती है। केवल भीतर की चालें उन्हें अलग करती हैं।

---

## जिज्ञासु पाठकों के लिए

सूचकांक प्रतिफल ≈ Σ (भार × शेयर प्रतिफल)। किसी एक शेयर या क्षेत्र का योगदान उसके भार और उसके प्रतिफल का गुणनफल है। मूल्य बदलने पर भार भी थोड़े खिसकते हैं, इसलिए एक दिन से अगले दिन किसी क्षेत्र का प्रभाव बदल सकता है।

---

## आरव पर वापसी

आरव क्षेत्रीय दृश्य खोलता है। IT ऊपर था, FMCG नीचे, और बैंक हल्के ऊपर। चचेरे भाई का बैंक शेयर हल्के चढ़ते बैंक सूचकांक के विरुद्ध गिरा था। सूचकांक कम हिला, पर दिन शांत नहीं था।

सुर्खी ने पूरे बाज़ार को एक संख्या में समेटा। उसने यह छोड़ दिया कि भीतर चाल कितनी फैली थी, और उसी के लिए आरव को नीचे झाँकना पड़ा।

---

## याद रखने योग्य एक प्रश्न

*जब सुर्खी वाला सूचकांक समतल बंद हो, तो उसके नीचे कौन-से क्षेत्र ऊपर खींच रहे थे और कौन-से नीचे?*

**सीधी बात:** क्षेत्रीय चालें बताती हैं कि आज का भारित औसत कैसे बना। वे यह नहीं बतातीं कि कल कौन-सा क्षेत्र आगे या पीछे रहेगा।

**टर्मिनल पर देखें:** [सेक्टर पल्स](/#sectorPanel)

---

*यह मार्गदर्शिका केवल सामान्य शैक्षिक उद्देश्य के लिए है। यह बताती है कि सूचकांक बाज़ार की चालों को कैसे समेटता है और यह व्यक्तिगत वित्तीय, निवेश या कर परामर्श या किसी शेयर/क्षेत्र पर मत नहीं है।*

### आगे पढ़ें

- **संबंधित मार्गदर्शिकाएँ:** [निफ्टी 50 वास्तव में क्या है](/hi/guides/what-is-nifty-50/) · [बाज़ार के सर्वोत्तम और सबसे कमजोर दिन प्रायः साथ क्यों आते हैं](/hi/guides/cost-of-missing-best-days/)
- **शब्दकोश पद:** [सूचकांक भार](/hi/glossary/#index-weight) · [बाजार व्यापकता](/hi/glossary/#market-breadth) · [मुक्त-प्रवाह](/hi/glossary/#free-float)

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/flat-index-active-market.hi.svg" alt="बार चार्ट जो दिखाता है कि समतल निफ्टी 50 के 0.11 प्रतिशत के मुकाबले IT 1.5 प्रतिशत चढ़ा और FMCG 0.9 प्रतिशत गिरा।" loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>9 दिसंबर 2026 को विपरीत क्षेत्रीय चालों ने निफ्टी को लगभग अपरिवर्तित रखा</figcaption>
</figure>
