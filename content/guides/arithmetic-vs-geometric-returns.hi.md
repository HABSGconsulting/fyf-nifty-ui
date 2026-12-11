---
title: "अंकगणितीय बनाम ज्यामितीय प्रतिफल: −50% की भरपाई के लिए +100% क्यों चाहिए"
slug: "arithmetic-vs-geometric-returns"
description: "साधारण औसत प्रतिफल कैसे भ्रम में डालते हैं, 50% की हानि के बाद बराबर आने के लिए 100% का लाभ क्यों चाहिए, और उतार-चढ़ाव की रगड़ आपकी चक्रवृद्धि पूँजी को कैसे घटाती है।"
canonical: "https://markets.fundyourfreedom.in/hi/guides/arithmetic-vs-geometric-returns/"
lang: "hi"
domain: "concepts"
track: "Numbers and the Maths of Money"
level: "foundation"
prerequisites: []
also_covers: ["गिरावट से उबरने का गणित", "औसत प्रतिफल बनाम वास्तविक चक्रवृद्धि प्रतिफल", "उतार-चढ़ाव की रगड़"]
terminal_section: "मार्गदर्शिकाएँ"
terminal_anchor: "/guides/"
last_reviewed: "2026-12-10"
---

# अंकगणितीय बनाम ज्यामितीय प्रतिफल: −50% की भरपाई के लिए +100% क्यों चाहिए

*इस मार्गदर्शिका के अंत तक, आप जान जाएँगे कि औसत प्रतिफल आपके खाते में बची वास्तविक राशि के बराबर क्यों नहीं होता, और किसी भी गिरावट के बाद भरपाई का गणित वास्तव में कैसे काम करता है।*

सुबह की चाय पर, दिव्या ने अर्जुन को अपने निवेश संग्रह का विवरण दिखाया। "पिछले वर्ष 50% का लाभ हुआ, इस वर्ष 50% की गिरावट आई," उसने कहा। "मेरा औसत प्रतिफल 0% है, इसलिए मुझे वहीं होना चाहिए जहाँ से मैंने शुरुआत की थी।"

अर्जुन ने स्क्रीन पर संकेत किया। "आपके खाते में शुरुआत में ₹100 थे, किंतु अभी यह केवल ₹75 दिखा रहा है।"

एक साधारण औसत संख्याओं को जोड़कर दो से भाग दे देता है। आपकी वास्तविक संपत्ति उन्हें गुणा करती है, और प्रतिशत का क्रम सामान्य जोड़ की तरह संतुलन नहीं बनाता।

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Drawdown Loss vs Required Gain to Break Even">
  <title>Drawdown Loss vs Required Gain to Break Even</title>
  <desc>गिरावट बनाम आवश्यक पुनर्प्राप्ति लाभ, जो धन की बहाली के गैर-रेखीय गणित को दर्शाते हैं।</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="arithmetic-vs-geometric-returns-hi__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="arithmetic-vs-geometric-returns-hi__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="arithmetic-vs-geometric-returns-hi__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="arithmetic-vs-geometric-returns-hi__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="arithmetic-vs-geometric-returns-hi__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="arithmetic-vs-geometric-returns-hi__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#arithmetic-vs-geometric-returns-hi__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#arithmetic-vs-geometric-returns-hi__blurShadow)"/>
  </g>

  <g id="arithmetic-vs-geometric-returns-hi__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">Drawdown Loss vs Required Gain to Break Even</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="421" y="762" width="148" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="495" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">11.1</text><text x="495" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">10% Loss</text></g><g><rect x="731" y="762" width="148" height="28" rx="18" fill="#C2410C" class="svga-candle" style="animation-delay:0.90s;"/><text x="805" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#C2410C" class="svga-late" style="animation-delay:1.15s;">25</text><text x="805" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">20% Loss</text></g><g><rect x="1041" y="685" width="148" height="105" rx="18" fill="#3730A3" class="svga-candle" style="animation-delay:1.25s;"/><text x="1115" y="665" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#3730A3" class="svga-late" style="animation-delay:1.50s;">100</text><text x="1115" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">50% Loss</text></g><g><rect x="1351" y="370" width="148" height="420" rx="18" fill="#DC2626" class="svga-candle" style="animation-delay:1.60s;"/><text x="1425" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#DC2626" class="svga-late" style="animation-delay:1.85s;">400</text><text x="1425" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">80% Loss</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">गिरावट बनाम आवश्यक पुनर्प्राप्ति लाभ, जो धन की बहाली के गैर-रेखीय गणित को दर्शाते हैं।</figcaption>
</figure>

## हानियों की विषमता

**प्रतिशत में गिरावट उस आधार को छोटा कर देती है जिस पर भविष्य के सभी लाभ काम करते हैं।** जब कोई निवेश आधा रह जाता है, तो वापस उसी स्तर पर पहुँचने के लिए उससे दोगुने प्रतिशत लाभ की आवश्यकता होती है।

मान लीजिए कि आपने ₹100 से शुरुआत की (*केवल उदाहरण के लिए*)। 50% की हानि से ₹50 निकल जाते हैं, और आपके पास केवल ₹50 बचते हैं। दोबारा ₹100 तक पहुँचने के लिए, आपको अछूते ₹100 के आधार पर ₹50 नहीं जोड़ने हैं; आपको वह ₹50 पूरी तरह से अपने बचे हुए ₹50 से ही बनाने होंगे। यह बची हुई पूँजी पर पूरे 100% का लाभ है।

| शिखर से गिरावट | ₹100 का रुपया मूल्य | बराबर आने के लिए आवश्यक लाभ |
| --- | --- | --- |
| −10% | ₹90 | +11.1% |
| −20% | ₹80 | +25% |
| −50% | ₹50 | +100% |
| −80% | ₹20 | +400% |
| −90% | ₹10 | +900% |

हानि का प्रत्येक अतिरिक्त प्रतिशत बिंदु आपके पूर्व स्तर को वापस पाने के लिए एक बहुत कठिन चढ़ाई खड़ी कर देता है। एक हल्की गिरावट की भरपाई थोड़ी अधिक बढ़त से हो जाती है; किंतु एक भारी गिरावट पहाड़ जैसी बन जाती है।

---

## अंकगणितीय बनाम ज्यामितीय: औसत का जाल

**अंकगणितीय प्रतिफल अलग-अलग अवधियों का साधारण औसत होता है, जबकि ज्यामितीय प्रतिफल वृद्धि की वास्तविक चक्रवृद्धि दर है।** एक केवल कागज़ के सारांश पर दिखने वाली बात बताता है; दूसरा यह बताता है कि आपके हाथ में वास्तव में कितने रुपये बचे हैं।

दिव्या के दो वर्षों को देखिए। पहले वर्ष में, ₹100 की राशि 50% बढ़कर ₹150 हो जाती है। दूसरे वर्ष में, ₹150 की राशि 50% गिरकर ₹75 रह जाती है।

- **अंकगणितीय औसत:** (+50% − 50%) ÷ 2 = 0% प्रति वर्ष।
- **ज्यामितीय प्रतिफल:** दो वर्षों में, ₹100 घटकर ₹75 रह गया। यह कुल 25% की हानि है, या चक्रवृद्धि आधार पर लगभग −13.4% प्रति वर्ष।

साधारण औसत शून्य हानि का भरोसा दिलाता है, किंतु चक्रवृद्धि की वास्तविकता ने उसकी आरंभिक बचत का एक-चौथाई भाग घटा दिया। जब भी प्रतिफल में उतार-चढ़ाव होता है, अंकगणितीय औसत सदा ज्यामितीय प्रतिफल से ऊँचा बैठता है। ये दोनों केवल तभी एक समान होते हैं जब हर वर्ष का प्रतिफल पूरी तरह एक जैसा रहे।

---

## उतार-चढ़ाव की रगड़: झटकों का छिपा हुआ प्रहार

**साधारण औसत और आपके चक्रवृद्धि प्रतिफल के बीच के अंतर को अस्थिरता की रगड़ (वोलेटिलिटी ड्रैग) कहा जाता है।** आपके निवेश संग्रह में जितने बड़े उतार-चढ़ाव होंगे, विज्ञापनों में पढ़े जाने वाले प्रतिफल और आपके पास बचने वाले वास्तविक धन के बीच का अंतर उतना ही बढ़ जाएगा।

दो रास्तों की तुलना कीजिए जो दो वर्षों में 10% प्रति वर्ष का समान अंकगणितीय औसत देते हैं (*केवल उदाहरण के लिए*):

- **शांत रास्ता:** पहले वर्ष में +10%, दूसरे वर्ष में +10%। ₹100 बढ़कर ₹110 होता है, फिर ₹121।
- **झटकों भरा रास्ता:** पहले वर्ष में +30%, दूसरे वर्ष में −10%। औसत अभी भी (+30% − 10%) ÷ 2 = 10% है। किंतु ₹100 बढ़कर ₹130 होता है, और फिर 10% गिरकर ₹117 रह जाता है।

दोनों रास्तों का औसत पूरी तरह समान 10% है, किंतु शांत रास्ता आपके पास ₹121 छोड़ता है जबकि झटकों भरा रास्ता केवल ₹117 छोड़ता है। यह ₹4 का अंतर अस्थिरता की रगड़ है। उतार-चढ़ाव धन को चुपचाप सोख लेते हैं, भले ही औसत देखने में ठीक-ठाक लगे। झटके जितने चौड़े होंगे, रास्ते में उतनी ही अधिक पूँजी का क्षरण होगा।

*जिज्ञासु पाठकों के लिए: एक प्रचलित नियम के अनुसार ज्यामितीय प्रतिफल लगभग अंकगणितीय औसत में से प्रसरण (मानक विचलन का वर्ग) का आधा घटाने पर मिलता है। अधिक अस्थिरता सीधे तौर पर चक्रवृद्धि प्रतिफल को दबा देती है।*

---

## जहाँ गणित लोगों को भ्रम में डालता है

- **प्रस्तुतियों और विज्ञापनों के औसत।** विक्रेता बहुधा कई वर्षों या संपत्ति वर्गों के साधारण अंकगणितीय औसत प्रस्तुत करते हैं क्योंकि यह संख्या उस राशि से गणितीय रूप से ऊँची होती है जो वास्तव में चक्रवृद्धि होकर किसी निवेशक को मिली।
- **छोटी गिरावटें भ्रामक रूप से सरल लगती हैं।** 20% की शिखर से गिरावट से उबरने के लिए 25% के लाभ की आवश्यकता होती है, जो प्रबंधनीय लगता है; किंतु जैसे ही गिरावट 50% से अधिक होती है, आवश्यक लाभ 100% को पार कर जाता है, जिससे उबरना एक अत्यंत कठिन कार्य बन जाता है।
- **पूँजी संरक्षण की अनदेखी।** क्योंकि हानियाँ भविष्य की चक्रवृद्धि को समान लाभों की तुलना में बहुत अधिक चोट पहुँचाती हैं, इसलिए बड़ी गिरावटों से बचना कभी-कभार मिलने वाली सट्टेबाजी की उछाल के पीछे भागने से गणितीय रूप से कहीं अधिक शक्तिशाली है।

---

## वापस चाय की चर्चा पर

अर्जुन ने एक कागज़ पर दिव्या को गणित समझाया। "आपके ₹100 बढ़कर ₹150 हुए, किंतु फिर आधा भाग गँवाने पर ₹75 उड़ गए, जिससे आपके पास केवल ₹75 बचे।"

दिव्या कागज़ को ध्यान से देखती रही। "अर्थात 50% की गिरावट को भरने के लिए 100% लाभ की आवश्यकता थी, 50% लाभ की नहीं।"

"पूरी तरह उचित," अर्जुन ने कहा। "औसत आपको केवल संख्याओं के बारे में बताते हैं; ज्यामिति आपके रुपयों का सच बताती है।"

---

## याद रखने योग्य एक प्रश्न

*पिछले प्रदर्शन की समीक्षा करते समय, क्या मैं केवल साधारण औसत देख रहा हूँ या वास्तविक चक्रवृद्धि वार्षिक वृद्धि दर?*

**सीधी बात:** उबरने के अंकगणित को समझना यह स्पष्ट करता है कि अपने अंतिम धन के निर्माण के लिए पूँजी को गहरी गिरावटों से बचाना अस्थिर शिखरों के पीछे भागने से कहीं अधिक महत्त्वपूर्ण है।

---

## अपनी समझ परखें

**1. यदि कोई निवेश 20% गिर जाता है, तो शेष बची राशि से बराबर आने के लिए कितने प्रतिशत लाभ की आवश्यकता है?**

- **A.** 20%
- **B.** 25%
- **C.** 30%
- **D.** 15%

<details><summary>उत्तर देखें</summary>

**B. 25%** — ₹100 से शुरुआत करने पर, 20% की गिरावट शेष राशि को ₹80 पर ला देती है। वापस ₹100 तक पहुँचने के लिए, आपको ₹80 के आधार पर ₹20 कमाने होंगे: (20 ÷ 80) × 100 = 25%।

</details>

**2. एक संपत्ति वर्ष 1 में +50% बढ़ती है और वर्ष 2 में −50% गिरती है। दोनों वर्षों में इसका चक्रवृद्धि ज्यामितीय परिणाम क्या है?**

- **A.** 0%
- **B.** +25%
- **C.** −25%
- **D.** −50%

<details><summary>उत्तर देखें</summary>

**C. −25%** — ₹100 50% बढ़कर ₹150 होता है, और फिर 50% गिरकर ₹75 रह जाता है। ₹100 पर कुल चक्रवृद्धि हानि ₹25 है, जो कि −25% है।

</details>

**3. निवेश संग्रह में अस्थिरता की रगड़ (वोलेटिलिटी ड्रैग) का मुख्य कारण क्या है?**

- **A.** गिरावट की अवधियों के बाद प्रतिफल के उतार-चढ़ाव से चक्रवृद्धि के आधार का घट जाना
- **B.** केवल अस्थिर कारोबारी दिनों पर लिए जाने वाले अधिक शुल्क
- **C.** लाभांश प्रतिफल और पूँजीगत लाभ के बीच का अंतर
- **D.** वर्ष के अंत के विवरणों पर लगाए जाने वाले सरकारी लेन-देन कर

<details><summary>उत्तर देखें</summary>

**A. गिरावट की अवधियों के बाद प्रतिफल के उतार-चढ़ाव से चक्रवृद्धि के आधार का घट जाना** — अस्थिरता की रगड़ इसलिए उत्पन्न होती है क्योंकि नकारात्मक प्रतिफल उस मूल आधार को सिकोड़ देते हैं जिस पर बाद के प्रतिफल चक्रवृद्धि होते हैं, जिससे साधारण औसत प्रतिफल और वास्तविक चक्रवृद्धि वृद्धि के बीच का अंतर चौड़ा हो जाता है।

</details>

---

*यह मार्गदर्शिका केवल सामान्य शैक्षिक उद्देश्य के लिए है। यह बाज़ार और आर्थिक आँकड़ों की कार्यप्रणाली समझाती है और व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।*

### आगे पढ़ें

- **संबंधित मार्गदर्शिकाएँ:** [Bogle's Return Decomposition: Earnings, Dividends, and Multiple Change](/hi/guides/bogle-return-decomposition/) · [Underwater Curves and Intra-Year Drawdowns: The Admission Price of Equity](/hi/guides/underwater-curves-intra-year-drawdowns/) · [Why the Market's Best and Worst Days Often Cluster Together](/hi/guides/cost-of-missing-best-days/)
- **शब्दावली:** [अंकगणितीय प्रतिफल](/hi/glossary/#arithmetic-return) · [ज्यामितीय प्रतिफल](/hi/glossary/#geometric-return) · [चक्रवृद्धि वार्षिक वृद्धि दर](/hi/glossary/#cagr) · [शिखर से गिरावट](/hi/glossary/#drawdown) · [अस्थिरता की रगड़](/hi/glossary/#volatility-drag)
