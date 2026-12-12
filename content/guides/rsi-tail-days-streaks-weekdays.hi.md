---
title: "RSI, बड़े चाल वाले दिन, लगातार सत्र और वार-आधारित दावे"
slug: "rsi-tail-days-streaks-weekdays"
description: "'सोमवार बाज़ार के लिए बुरे होते हैं' जैसे दावे को कैसे परखें, और नमूने के आकार के साथ RSI, लगातार सत्र व 2% वाले दिन क्या बताते और क्या नहीं बताते।"
canonical: "https://markets.fundyourfreedom.in/hi/guides/rsi-tail-days-streaks-weekdays/"
lang: "hi"
track: "Charts"
terminal_section: "लगातार सत्र और फैलाव"
terminal_anchor: "/#streaksGrid"
last_reviewed: "2026-12-09"
domain: "markets"
level: "applied"
prerequisites: ["probability-plain-words", "fat-tails-and-skew", "samples-windows-overlap"]
also_covers: ["Relative Strength Index (RSI)", "2% Tail Days & Winning Streaks", "Day-of-Week Market Myths"]
---

# RSI, बड़े चाल वाले दिन, लगातार सत्र और वार-आधारित दावे

*इस मार्गदर्शिका को पढ़ने के बाद आप जान जाएँगे कि "सोमवार बाज़ार के लिए बुरे होते हैं" जैसे दावे को कैसे परखें, RSI, लगातार सत्र और 2% वाले दिन क्या बताते और क्या नहीं बताते, और हर एक में नमूने का आकार क्यों मायने रखता है।*

रिया एक वीडियो रील देखती है: "सोमवार बाज़ार के लिए बुरे होते हैं।" उसका मित्र कुणाल कहता है, "जाँचो। कितने सोमवार, और क्या हुआ?"

नीचे दिए सभी आँकड़े 1 जनवरी से 9 दिसंबर 2026 तक निफ्टी 50 के 231 दैनिक कदमों पर हैं। यह केवल एक वर्ष है, इसलिए हर संख्या विवरण है, कोई नियम नहीं। "बुरा" का अर्थ कम चढ़ने वाले दिन, ऋणात्मक औसत प्रतिफल या बड़ी गिरावटें हो सकता है, इसलिए तालिका तीनों दिखाती है।

---

## रील की जाँच

| वार | गिने गए दिन | ऊपर बंद दिन | औसत प्रतिफल | चाल का औसत आकार |
| --- | --- | --- | --- | --- |
| सोमवार | 47 | 57% | +0.01% | 0.85% |
| मंगलवार | 43 | 42% | +0.03% | 0.68% |
| बुधवार | 49 | 53% | +0.13% | 0.71% |
| गुरुवार | 45 | 49% | −0.08% | 0.66% |
| शुक्रवार | 45 | 53% | −0.04% | 0.74% |

*दो विशेष रविवार सत्र छोड़े गए हैं। 47 में से दो सोमवार (2 फरवरी और 9 नवंबर) रविवार सत्र के बाद आए, इसलिए उनके कदम शुक्रवार से नहीं मापे गए। चाल का आकार दिशा नहीं देखता।*

सोमवार 57% दिनों में ऊपर रहे और उनका औसत प्रतिफल लगभग शून्य रहा, इसलिए 2026 में रील का दावा नहीं दिखा। सोमवार की औसत चाल सबसे बड़ी रही, जो सप्ताहांत अंतर या संयोग से हो सकती है।

**पाँच वारों में सबसे कमजोर चुनेंगे तो वह बुरा ही दिखेगा।** मंगलवार का 42% ऊपर बंद होना (43 में से 18) ऐसा ही शोर है: इसका 95% सीमा लगभग 28% से 57% तक फैलता है।

इन्हीं 229 दिनों पर वारों के नाम मनमाने ढंग से बदलने पर भी आधे से अधिक प्रयासों में इतना बड़ा अंतर (57% बनाम 42%) अपने-आप आ जाता है। वर्ष के पहले आधे में सोमवार 56% और दूसरे आधे में 59% ऊपर रहे। एक वर्ष न कोई वार-पैटर्न सिद्ध कर सकता है, न उसे पूरी तरह अस्वीकार कर सकता है।

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="सप्ताह के दिनों के अनुसार बढ़त वाले दिनों का प्रतिशत (2026 नमूना)">
  <title>सप्ताह के दिनों के अनुसार बढ़त वाले दिनों का प्रतिशत (2026 नमूना)</title>
  <desc>2026 के नमूने में सप्ताह के दिनों के अनुसार बढ़त वाले सत्रों का प्रतिशत: यह अंतर सामान्य सांख्यिकीय उतार-चढ़ाव के भीतर है।</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="rsi-tail-days-streaks-weekdays-hi__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="rsi-tail-days-streaks-weekdays-hi__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="rsi-tail-days-streaks-weekdays-hi__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="rsi-tail-days-streaks-weekdays-hi__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="rsi-tail-days-streaks-weekdays-hi__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="rsi-tail-days-streaks-weekdays-hi__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#rsi-tail-days-streaks-weekdays-hi__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#rsi-tail-days-streaks-weekdays-hi__blurShadow)"/>
  </g>

  <g id="rsi-tail-days-streaks-weekdays-hi__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">सप्ताह के दिनों के अनुसार बढ़त वाले दिनों का प्रतिशत (2026 नमूना)</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="405" y="370" width="119" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="464" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">57</text><text x="464" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">सोमवार</text></g><g><rect x="653" y="481" width="119" height="309" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="712" y="461" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">42</text><text x="712" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">मंगलवार</text></g><g><rect x="901" y="400" width="119" height="390" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.25s;"/><text x="960" y="380" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.50s;">53</text><text x="960" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">बुधवार</text></g><g><rect x="1149" y="429" width="119" height="361" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.60s;"/><text x="1208" y="409" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.85s;">49</text><text x="1208" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">गुरुवार</text></g><g><rect x="1397" y="400" width="119" height="390" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.95s;"/><text x="1456" y="380" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:2.20s;">53</text><text x="1456" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">शुक्रवार</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">2026 के नमूने में सप्ताह के दिनों के अनुसार बढ़त वाले सत्रों का प्रतिशत: यह अंतर सामान्य सांख्यिकीय उतार-चढ़ाव के भीतर है।</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## लगातार सत्र संयोग से भी बनते हैं

**लगातार सत्र (Streak) एक के बाद एक ऊपर या नीचे बंद होने वाले दिनों की लड़ी है।** 2026 में सबसे लंबी ऊपर की लड़ी 7 दिनों की और सबसे लंबी नीचे की लड़ी भी 7 दिनों की रही।

यह सुनने में विशेष लगता है, पर संयोग भी यही करता है। 51% चित की संभावना वाले सिक्के को 231 बार उछालने पर 90% प्रयासों में सबसे लंबी लड़ी 6 से 12 के बीच आती है, मध्यिका 8। इसलिए 7 दिनों की लड़ी सामान्य है। लड़ी बताती है कि क्या हुआ, यह नहीं कि आगे क्या होगा।

---

## बड़े चाल वाले दिन (Tail Days) गुच्छों में आते हैं

**यहाँ टेल डे वह दिन है जब निफ्टी का बंद किसी भी दिशा में 2% से अधिक हिला।** 231 कदमों में ऐसे 11 दिन आए, अर्थात लगभग 5%।

उनमें से नौ दो अवधियों में आए: छह 13 मार्च से 8 अप्रैल के बीच, और तीन नवंबर में। 11 में से तीन सोमवार थे, जबकि सभी सत्रों में सोमवार लगभग पाँचवाँ भाग हैं, इसलिए कोई संकेत नहीं कि बड़े दिन किसी विशेष वार को अधिक आते हैं।

---

## गति मापने के रूप में RSI

**RSI (रिलेटिव स्ट्रेंथ इंडेक्स) मापता है कि पिछले 14 दिनों की चालें एक ओर कितनी झुकी रहीं।** यह प्रति दिन औसत बढ़त की तुलना प्रति दिन औसत गिरावट से करता है। RSI = 100 − 100 ÷ (1 + औसत बढ़त ÷ औसत गिरावट)।

बराबर बढ़त और गिरावट पर 50 आता है। 70 का अर्थ है औसत बढ़त औसत गिरावट की लगभग 2.3 गुना रही। 30 का अर्थ इसका उल्टा। 70 और 30 की रेखाएँ सामान्य चार्ट परंपराएँ हैं; उन पर अपने-आप कुछ विशेष नहीं होता।

9 दिसंबर 2026 तक के पिछले 14 कदमों में सरल रूप से औसत बढ़त लगभग 140 अंक प्रति दिन और औसत गिरावट लगभग 88 अंक रही, जिससे RSI लगभग 62 बनता है। अधिकतर चार्टों की स्मूथ विधि लगभग 65 देती है। दोनों तरह से हालिया 14 दिन ऊपर की ओर झुके रहे।

2026 की 218 दैनिक रीडिंग में RSI 15 दिन (7%) 70 से ऊपर और 24 दिन (11%) 30 से नीचे रहा। ये संख्याएँ वर्ष का विवरण हैं; यह नहीं बतातीं कि उसके बाद क्या हुआ।

---

## इन्हें उचित अनुपात में रखना

**इनमें से कोई भी उपकरण समय नहीं चुनता।** वार-आधारित दर, लड़ी की लंबाई, बड़े दिनों की गिनती या RSI पिछली चालों का वर्णन करते हैं। हर एक के साथ नमूने का आकार होना चाहिए, और छोटे इतिहास पर कोई भी सार्थक दिख सकता है।

---

## जिज्ञासु पाठकों के लिए

ऊपर-बंद सीमाएँ विल्सन 95% अंतराल हैं (मंगलवार 43 में से 18)। वार-फेरबदल और लड़ी अनुकरण कम से कम 20,000 बार चलाए गए (लड़ी में ऊपर-दिन संभावना 0.506)। स्मूथ RSI वाइल्डर विधि से है: नया औसत = (पिछला औसत × 13 + नया मान) ÷ 14। आँकड़े 9 दिसंबर 2026 को प्राप्त 232 दैनिक बंद हैं, जो NSE की आधिकारिक श्रृंखला से हल्के भिन्न हो सकते हैं।

---

## रील पर वापसी

रिया कुणाल को तालिका दिखाती है। "सैंतालीस सोमवार, 57% समय ऊपर," वह कहती है। "रील ने न नमूने का आकार बताया, न वर्ष।"

कुणाल सिर हिलाता है। "तो एक वर्ष इस दावे का समर्थन नहीं करता, और न ही एक वर्ष इसे अंतिम रूप से निश्चित कर सकता है।"

---

## याद रखने योग्य एक प्रश्न

*जब कोई दावा करे कि कोई वार, लगातार सत्र या संकेतक बाज़ार की दिशा बताता है, तो उसने कितने दिन गिने — और क्या संयोग भी वैसा ही दिखता?*

**सीधी बात:** वार-आधारित दरें, लगातार सत्र, बड़े चाल वाले दिन और RSI पिछले सत्रों का वर्णन करते हैं; इनमें से कोई अगले सत्र की भविष्यवाणी नहीं करता।

**टर्मिनल पर देखें:** [लगातार सत्र और फैलाव](/#streaksGrid)

---

*यह मार्गदर्शिका केवल सामान्य शैक्षिक उद्देश्य के लिए है। यह पिछली सूचकांक चालों और चार्ट संकेतकों का वर्णन करती है और मूल्यों की भविष्यवाणी या व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।*

### आगे पढ़ें

- **संबंधित मार्गदर्शिकाएँ:** [वॉटरफॉल कैलेंडर, सेतु (ब्रिज) और चलते औसत कैसे पढ़ें](/hi/guides/waterfall-calendar-bridges-moving-averages/) · [बाज़ार के सर्वोत्तम और सबसे कमजोर दिन प्रायः साथ क्यों आते हैं](/hi/guides/cost-of-missing-best-days/)
- **शब्दकोश पद:** [RSI](/hi/glossary/#rsi) · [बड़े चाल वाला दिन](/hi/glossary/#tail-day) · [नमूने का आकार](/hi/glossary/#sample-size)

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/rsi-tail-days-streaks-weekdays.hi.svg" alt="2026 में Nifty 50 के वार-वार बढ़त वाले दिनों का प्रतिशत तुलना बार चार्ट, जो 42% से 57% के बीच है।" loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>विभिन्न वारों में बढ़त वाले सत्रों का प्रतिशत केवल सांख्यिकीय शोर दर्शाता है</figcaption>
</figure>
