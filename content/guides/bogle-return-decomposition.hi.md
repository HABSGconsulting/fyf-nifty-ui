---
title: "बोगल का प्रतिफल विभाजन: आय, लाभांश और गुणांक में बदलाव"
slug: "bogle-return-decomposition"
description: "किसी सूचकांक का प्रतिफल आय वृद्धि, लाभांश और P/E गुणांक के बदलाव में कैसे बँटता है, और यह कैसे पढ़ें कि पिछली बढ़त किसने चलाई।"
canonical: "https://markets.fundyourfreedom.in/hi/guides/bogle-return-decomposition/"
lang: "hi"
track: "Returns & Compounding"
terminal_section: "पिछले प्रतिफल"
terminal_anchor: "/#returnsGrid"
last_reviewed: "2026-12-09"
domain: "markets"
level: "applied"
prerequisites: ["arithmetic-vs-geometric-returns"]
also_covers: ["Earnings, EPS and the P/E Ratio"]
---

# बोगल का प्रतिफल विभाजन: आय, लाभांश और गुणांक में बदलाव

*इस मार्गदर्शिका को पढ़ने के बाद आप सूचकांक के प्रतिफल के तीन इंजन जान जाएँगे, और यह पहचान सकेंगे कि बढ़त कंपनियों की अधिक कमाई से आई या लोगों के अधिक मूल्य चुकाने से।*

रोहन एक सुर्खी पढ़ता है: "पिछले वर्ष निफ्टी ने 14% दिया" (*उदाहरण संख्या*)। उसकी सहकर्मी स्नेहा कहती है, "तो कंपनियों ने 14% अधिक कमाया।" रोहन भौंहें सिकोड़ता है। "या लोगों ने उसी कमाई के लिए अधिक मूल्य चुका दिया।"

कौन ठीक है? संभवतः दोनों, और उत्तर को अलग-अलग बाँटने का एक ढंग है।

---

## मूल्य = आय × गुणांक

**सूचकांक स्तर दो चीज़ों का गुणनफल है: कंपनियाँ कितना कमाती हैं, और लोग उस कमाई के हर रुपये के लिए कितना चुकाते हैं।** दूसरी संख्या मूल्य-से-आय अनुपात या [P/E](/hi/glossary/#pe-ratio) है, जिसे *गुणांक* भी कहते हैं। 20 के P/E का अर्थ है हर ₹1 की वार्षिक आय के लिए ₹20 चुकाना।

इसलिए मूल्य दो कारणों से बढ़ सकता है। आय बढ़े, या गुणांक बढ़े। लाभांश ऊपर से तीसरा स्रोत जोड़ता है।

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="बोगल का प्रतिफल विभाजन (व्यावहारिक उदाहरण)">
  <title>बोगल का प्रतिफल विभाजन (व्यावहारिक उदाहरण)</title>
  <desc>15.3% का कुल प्रतिफल कैसे आय वृद्धि, गुणांक बदलाव और लाभांश आय में विभाजित होता है (केवल उदाहरणार्थ)।</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="bogle-return-decomposition-hi__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="bogle-return-decomposition-hi__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="bogle-return-decomposition-hi__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="bogle-return-decomposition-hi__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="bogle-return-decomposition-hi__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="bogle-return-decomposition-hi__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#bogle-return-decomposition-hi__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#bogle-return-decomposition-hi__blurShadow)"/>
  </g>

  <g id="bogle-return-decomposition-hi__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">बोगल का प्रतिफल विभाजन (व्यावहारिक उदाहरण)</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B">कुल सूचकांक प्रतिफल में प्रत्येक इंजन का योगदान</text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="405" y="571" width="119" height="219" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="464" y="551" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">8</text><text x="464" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">आय वृद्धि</text></g><g><rect x="653" y="637" width="119" height="153" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="712" y="617" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">5.6</text><text x="712" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">गुणांक बदलाव (P/E)</text></g><g><rect x="901" y="755" width="119" height="35" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.25s;"/><text x="960" y="735" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.50s;">1.3</text><text x="960" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">लाभांश प्रतिफल</text></g><g><rect x="1149" y="762" width="119" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.60s;"/><text x="1208" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.85s;">0.4</text><text x="1208" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">चक्रवृद्धि प्रभाव</text></g><g><rect x="1397" y="370" width="119" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.95s;"/><text x="1456" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:2.20s;">15.3</text><text x="1456" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">कुल प्रतिफल</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">15.3% का कुल प्रतिफल कैसे आय वृद्धि, गुणांक बदलाव और लाभांश आय में विभाजित होता है (केवल उदाहरणार्थ)।</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## तीन इंजन

**वैनगार्ड के संस्थापक जॉन बोगल ने शेयर प्रतिफल को भागों में बाँटा।** उन्होंने पहले दो को "निवेश प्रतिफल" और तीसरे को "अनुमान आधारित प्रतिफल" कहा।

- **आय वृद्धि।** कंपनियों ने अधिक कमाया।
- **लाभांश।** कंपनियों ने कमाई का कुछ भाग नकद में बाँटा।
- **गुणांक में बदलाव।** निवेशकों ने हर रुपये की कमाई के लिए अधिक या कम मूल्य चुकाया।

**सरल नियम: कुल प्रतिफल ≈ आय वृद्धि + लाभांश प्रतिफल + गुणांक में बदलाव।**

*जिज्ञासु पाठकों के लिए: मूल्य प्रतिफल = (1 + आय वृद्धि) × (1 + गुणांक बदलाव) − 1। तीनों को सीधा जोड़ना एक निकट अनुमान है, क्योंकि दोनों प्रभाव एक-दूसरे पर भी जुड़ते हैं।*

---

## एक हल किया उदाहरण

**गणना दिखाने के लिए यहाँ एक काल्पनिक वर्ष है (*केवल उदाहरण के लिए*)।**

| चरण | आरंभ | अंत | बदलाव |
| --- | --- | --- | --- |
| सूचकांक आय (उदाहरण) | 1,000 | 1,080 | +8.0% |
| P/E गुणांक | 20.00 | 21.11 | +5.6% |
| सूचकांक स्तर | 20,000 | 22,800 | **+14.0%** |
| लाभांश प्रतिफल | — | — | लगभग +1.3% |
| कुल प्रतिफल | — | — | लगभग **+15.3%** |

तो 14% के दो स्रोत थे। आय ने 8.0 अंक दिए, और ऊँचे गुणांक ने 5.6। इनका जोड़ 13.6 है, और अंतिम 0.4 दोनों के संयुक्त प्रभाव से आता है। इस चाल का लगभग 40% भाग गुणांक से आया। फिर लाभांश ने लगभग 1.3 अंक जोड़े जो मूल्य सूचकांक नहीं दिखाता।

---

## हर इंजन क्या बताता है

**आय और लाभांश बताते हैं कि व्यवसायों ने क्या दिया। गुणांक बताता है कि लोग कितना चुकाने को तैयार थे।** गुणांक मनोदशा, ब्याज दरों और अपेक्षाओं के साथ बदलता है, इसलिए एक ही वर्ष में बहुत झूल सकता है। अमेरिकी शेयरों पर बोगल के अध्ययन में पाया गया कि लंबी अवधि में अधिकांश प्रतिफल आय और लाभांश से आया, जबकि भावनात्मक गुणांक बदलाव अधिकतर छोटी अवधियों में दिखे।

निफ्टी पर यही पैटर्न किस सीमा तक बैठता है, यह अवधि पर निर्भर करता है। यह मार्गदर्शिका केवल पीछे देखती है। बोगल ने इन भागों का उपयोग अनुमान लगाने के लिए भी किया, पर यहाँ हम इन्हें आगे नहीं बढ़ा रहे।

---

## यह कहाँ भ्रमित कर सकता है

**गुणांक बचा हुआ भाग है।** आय गिनने के बाद जो बचता है वह इसमें आ जाता है — मनोदशा से लेकर ब्याज दरों और लेखांकन के बदलाव तक।

**ऊँचे गुणांक का अर्थ सदैव उत्साह नहीं होता।** मान लीजिए सूचकांक स्थिर है, पर आय 20% गिर जाए। गुणांक 25% बढ़ जाता है (1 ÷ 0.8), चाहे किसी का उत्साह न बढ़ा हो। यह इसलिए बढ़ा क्योंकि नीचे की आय सिकुड़ गई (*काल्पनिक संख्याएँ*)।

**विभाजन परिभाषा पर निर्भर करता है।** पिछली या आगे की आय, और पृथक या समेकित आँकड़े अलग विभाजन देते हैं। यदि अवधि में आय गिनने का ढंग बदल जाए, तो तुलना टूट सकती है। सदैव स्रोत की परिभाषा जाँचें।

**अवधि से उत्तर बदलता है।** एक वर्ष में गुणांक भारी पड़ सकता है, जबकि दस वर्षों में प्रायः आय और लाभांश प्रमुख रहते हैं। हर बार समान अवधि की तुलना करें।

---

## कार्यालय में वापसी

स्नेहा तालिका देखती है। "तो आय लगभग 8% बढ़ी, और गुणांक ने लगभग 5.6 जोड़े।" रोहन सिर हिलाता है। "और लाभांश उसके ऊपर है।"

स्नेहा कहती है, "अगली बार जब सुर्खी कहे 'निफ्टी ने 14% दिया', तो मुझे पूछना होगा कि वह कहाँ से आया।"

---

## याद रखने योग्य एक प्रश्न

*जब किसी प्रतिफल की सुर्खी दिखे, तो उसमें से कितना आय और लाभांश से आया, और कितना गुणांक के बदलाव से?*

**सीधी बात:** तीनों इंजन बताते हैं कि पिछला प्रतिफल कहाँ से बना। वे यह नहीं बता सकते कि अगला प्रतिफल कौन-सा इंजन चलाएगा, या गुणांक बढ़ेगा या घटेगा।

**टर्मिनल पर देखें:** [पिछले प्रतिफल](/#returnsGrid)

---

*यह मार्गदर्शिका केवल सामान्य शैक्षिक उद्देश्य के लिए है। यह पिछले प्रतिफलों का वर्णन करती है और व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।*

### आगे पढ़ें

- **संबंधित मार्गदर्शिकाएँ:** [प्राइस इंडेक्स बनाम टोटल रिटर्न (TRI) और डिविडेंड यील्ड के जाल](/hi/guides/price-index-vs-tri-dividend-yield/) · [मार्च 2021 का बदलाव: निफ्टी P/E की समान तुलना यहाँ से क्यों आरंभ होती है](/hi/guides/nifty-pe-march-2021-shift/) · [हर का जाल: FTSE 100 पिछले P/E के बारे में क्या सिखाता है](/hi/guides/pe-denominator-trap/)
- **शब्दकोश पद:** [P/E अनुपात](/hi/glossary/#pe-ratio) · [डिविडेंड यील्ड](/hi/glossary/#dividend-yield) · [कुल प्रतिफल](/hi/glossary/#total-return)

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/bogle-return-decomposition.hi.svg" alt="सूत्र जो दर्शाता है कि कुल प्रतिफल लाभांश आय, आय वृद्धि और P/E गुणांक बदलाव का योग है।" loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>कुल इक्विटी प्रतिफल तीन बुनियादी चालकों में कैसे बँटता है</figcaption>
</figure>
