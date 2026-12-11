---
title: "शिखर से नीचे के वक्र और वर्ष के भीतर गिरावट: इक्विटी का प्रवेश मूल्य"
slug: "underwater-curves-intra-year-drawdowns"
description: "कोई वर्ष ऊपर बंद होकर भी गहरी गिरावट क्यों झेल सकता है, शिखर से नीचे का वक्र गहराई और अवधि कैसे दिखाता है, और वापसी के समय को एक सीमाएँ में कैसे पढ़ें।"
canonical: "https://markets.fundyourfreedom.in/hi/guides/underwater-curves-intra-year-drawdowns/"
lang: "hi"
track: "Volatility & Risk"
terminal_section: "सर्वकालिक उच्च और गिरावट"
terminal_anchor: "/#drawdownTrackerSection"
last_reviewed: "2026-12-09"
domain: "markets"
level: "applied"
prerequisites: ["arithmetic-vs-geometric-returns", "risk-volatility-and-loss"]
also_covers: ["Peak-to-Trough Market Fall", "Maximum Drawdown & Recovery Time", "Intra-Year Market Corrections"]
---

# शिखर से नीचे के वक्र और वर्ष के भीतर गिरावट: इक्विटी का प्रवेश मूल्य

*इस मार्गदर्शिका को पढ़ने के बाद आप जान जाएँगे कि कोई वर्ष "ऊपर" बंद होकर भी गहरी गिरावट क्यों रख सकता है, शिखर से नीचे का वक्र उसे कैसे दिखाता है, और वापसी के समय को एक सीमाएँ में कैसे पढ़ें।*

फरहान अपना वर्ष-अंत विवरण खोलता है। 2020 में निफ्टी लगभग 15% ऊपर बंद हुआ था, और विवरण भी यही कहता है। पर उसे मार्च अभी भी याद है, जब स्क्रीन लाल थी और समाचार "क्रैश" बोल रहे थे।

दोनों स्मृतियाँ सत्य हैं। वर्ष-अंत संख्या केवल आरंभ और अंत रखती है, और बीच की गिरावटों को लोग इक्विटी का "प्रवेश मूल्य" कहते हैं — वह असुविधा जो इसके साथ आ सकती है। यह कोई शुल्क नहीं है जो किसी निश्चित परिणाम की गारंटी दे।

---

## एक वर्ष की दो संख्याएँ

**कैलेंडर-वर्ष प्रतिफल पहले दिन की तुलना अंतिम दिन से करता है। शिखर से गिरावट (Drawdown) किसी शिखर से उसके बाद के सबसे निचले स्तर तक की कमी मापती है।** दोनों अलग प्रश्नों के उत्तर देती हैं।

*वर्ष के भीतर गिरावट* एक ही कैलेंडर वर्ष के भीतर होती है। कुछ गिरावटें लंबी चलती हैं और कई वर्षों तक फैलती हैं, जैसे 2008 में।

2020 में निफ्टी 50 मूल्य सूचकांक 2019 के अंत से लगभग 14.9% ऊपर बंद हुआ। फिर भी यह 14 जनवरी के 12,362 के बंद स्तर से 23 मार्च के 7,610 के बंद स्तर तक लगभग 38.4% गिरा था। वर्ष बीच में गहरी गिरावट के साथ "ऊपर" बंद हुआ।

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="शिखर से नीचे का वक्र: गहराई और सुधार">
  <title>शिखर से नीचे का वक्र: गहराई और सुधार</title>
  <desc>शिखर से नीचे का वक्र (अंडरवाटर कर्व) पिछले उच्च स्तर से सबसे निचले बिंदु तक की गिरावट को दर्शाता है और नए शिखर तक शून्य से नीचे ही रहता है।</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="underwater-curves-intra-year-drawdowns-hi__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="underwater-curves-intra-year-drawdowns-hi__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#0F766E" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#0F766E" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="underwater-curves-intra-year-drawdowns-hi__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="underwater-curves-intra-year-drawdowns-hi__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="underwater-curves-intra-year-drawdowns-hi__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="underwater-curves-intra-year-drawdowns-hi__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#underwater-curves-intra-year-drawdowns-hi__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#underwater-curves-intra-year-drawdowns-hi__blurShadow)"/>
  </g>

  <g id="underwater-curves-intra-year-drawdowns-hi__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="168" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">शिखर से नीचे का वक्र: गहराई और सुधार</text>
    <text x="960" y="218" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <line x1="300.0" y1="760.0" x2="1640.0" y2="760.0" stroke="#D6CBB8" stroke-width="1.8" stroke-dasharray="6 6"/><text x="280.0" y="768.0" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#64748B">-12</text><line x1="300.0" y1="642.5" x2="1640.0" y2="642.5" stroke="#D6CBB8" stroke-width="1.8" stroke-dasharray="6 6"/><text x="280.0" y="650.5" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#64748B">19</text><line x1="300.0" y1="525.0" x2="1640.0" y2="525.0" stroke="#D6CBB8" stroke-width="1.8" stroke-dasharray="6 6"/><text x="280.0" y="533.0" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#64748B">50</text><line x1="300.0" y1="407.5" x2="1640.0" y2="407.5" stroke="#D6CBB8" stroke-width="1.8" stroke-dasharray="6 6"/><text x="280.0" y="415.5" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#64748B">81</text><line x1="300.0" y1="290.0" x2="1640.0" y2="290.0" stroke="#D6CBB8" stroke-width="1.8" stroke-dasharray="6 6"/><text x="280.0" y="298.0" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#64748B">112</text><line x1="300.0" y1="760.0" x2="1640.0" y2="760.0" stroke="#1E293B" stroke-width="3"/>
    <text x="300.0" y="806.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="700" fill="#1E293B">शिखर</text><text x="568.0" y="806.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="700" fill="#1E293B">गिरावट प्रारंभ</text><text x="836.0" y="806.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="700" fill="#1E293B">न्यूनतम स्तर</text><text x="1104.0" y="806.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="700" fill="#1E293B">वापसी</text><text x="1372.0" y="806.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="700" fill="#1E293B">पूर्ण सुधार</text><text x="1640.0" y="806.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="700" fill="#1E293B">नया शिखर</text>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">शिखर से नीचे का वक्र (अंडरवाटर कर्व) पिछले उच्च स्तर से सबसे निचले बिंदु तक की गिरावट को दर्शाता है और नए शिखर तक शून्य से नीचे ही रहता है।</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## शिखर से नीचे का वक्र

**शिखर से नीचे का वक्र (Underwater curve) हर दिन दिखाता है कि सूचकांक अपने पिछले उच्चतम स्तर से कितना नीचे है।** नए उच्चतम स्तर वाले दिन वक्र शून्य पर रहता है। जब सूचकांक गिरता है, वक्र शून्य से नीचे जाता है और नया उच्चतम स्तर बनने तक वहीं रहता है।

*जिज्ञासु पाठकों के लिए: गिरावट = (वर्तमान स्तर ÷ पिछला शिखर) − 1। 100 से 62 तक की गिरावट −38% है।*

यह वक्र दो बातें एक साथ दिखाता है। **गहराई** बताती है कि यह कितना नीचे गया। **अवधि** बताती है कि यह कितने समय तक शिखर से नीचे रहा। शीघ्रता से लौटने वाली गहरी गिरावट और लंबे समय तक टिकने वाली हल्की गिरावट इस वक्र पर पूरी तरह अलग दिखती हैं।

---

## गिरावट की भरपाई अधिक क्यों लगती है

**वापस लौटने के लिए आवश्यक बढ़त गिरावट से बड़ी होती है।** 38.4% गिरावट के बाद पुराने शिखर तक लौटने के लिए सूचकांक को लगभग 62% चढ़ना पड़ता है (12,362 ÷ 7,610 ≈ 1.62)। 60% गिरावट के बाद लगभग 150% बढ़त चाहिए।

इसीलिए शिखर से नीचे का वक्र उपयोगी है। यह गहराई को सामने रखता है, जिसे साधारण वार्षिक प्रतिफल छिपा देता है।

---

## वापसी का समय एक सीमाएँ के रूप में

**पिछली गिरावटों को पुराने शिखर तक लौटने में बहुत अलग समय लगा।** यहाँ निफ्टी 50 मूल्य सूचकांक के दैनिक बंद स्तरों से तीन उदाहरण हैं। इनमें लाभांश शामिल नहीं है।

| शिखर बंद | सबसे निचला बंद | गिरावट | पुराने शिखर से ऊपर पहला बंद | शिखर से वापसी |
| --- | --- | --- | --- | --- |
| 8 जन 2008 (6,288) | 27 अक्टू 2008 (2,524) | −59.9% | नव 2010 | लगभग 2 वर्ष 10 माह |
| 9 नव 2010 (6,302) | 20 दिस 2011 (4,544) | −27.9% | 1 नव 2013 (6,307) | लगभग 3 वर्ष |
| 14 जन 2020 (12,362) | 23 मार्च 2020 (7,610) | −38.4% | 9 नव 2020 | लगभग 10 माह |

अतः वापसी का समय एक वर्ष से कम से लेकर लगभग तीन वर्ष तक रहा। तीन घटनाएँ छोटा नमूना हैं और बताती हैं कि क्या हुआ, न कि क्या होगा। कोई दूसरा सूचकांक, एकल शेयर या दूसरा काल बहुत अलग दिख सकता है, और कुछ गिरावटें कभी पूरी तरह नहीं लौटतीं।

---

## यह कहाँ भ्रमित कर सकता है

**पिछली वापसी कोई वचन नहीं है।** तालिका की हर गिरावट बाद में भर गई। यह अतीत बताता है और कोई गारंटी नहीं देता कि अगली गिरावट भी उसी ढंग या समय में लौटेगी।

**आँकड़ों की आवृत्ति मायने रखती है।** महीने के अंत का चार्ट सबसे निचला दिन छोड़ सकता है। दैनिक बंद अधिक गिरावट पकड़ते हैं, और दिन के भीतर के निचले स्तर और नीचे जाते हैं।

**लाभांश चढ़ाई थोड़ी छोटी करते हैं।** लाभांश गिनने पर वापसी कुछ पहले दिखती है। देखें [प्राइस इंडेक्स बनाम TRI](/hi/guides/price-index-vs-tri-dividend-yield/)।

**इसे देखना और इसे जीना अलग है।** वक्र दिखाता है कि सूचकांक ने क्या किया। यह नहीं दिखाता कि गिरावट के बीच किसी व्यक्ति ने क्या किया, और हर व्यक्ति का परिणाम उसके अपने समय और चुनाव पर निर्भर करता है।

---

## अच्छा वर्ष भी कठिन क्यों लगता है

**स्मृति निचले स्तर याद रखती है, जबकि विवरण केवल अंत।** यही बात [दिशा बनाम विस्तार मार्गदर्शिका](/hi/guides/direction-vs-width-market-temperament/) में है: अंतिम बिंदु ऊबड़-खाबड़ मार्ग छिपा सकता है।

---

## विवरण पर वापसी

फरहान 2020 का शिखर से नीचे का वक्र देखता है। वह मार्च के अंत तक −38% गया था और नवंबर तक शून्य पर लौट आया। वह कहता है, "तो विवरण भी ठीक था, और मार्च की मेरी स्मृति भी।"

---

## याद रखने योग्य एक प्रश्न

*कोई वर्ष कहाँ समाप्त हुआ, इसके साथ-साथ वह अपने शिखर से कितना नीचे गया और कितने समय तक?*

**सीधी बात:** वक्र यह नहीं बता सकता कि अगली गिरावट कब आएगी, कितनी गहरी होगी, या कब और कैसे लौटेगी।

**टर्मिनल पर देखें:** [सर्वकालिक उच्च और गिरावट](/#drawdownTrackerSection)

---

*यह मार्गदर्शिका केवल सामान्य शैक्षिक उद्देश्य के लिए है। यह पिछली बाज़ार गिरावटों का वर्णन करती है और व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।*

### आगे पढ़ें

- **संबंधित मार्गदर्शिकाएँ:** [दिशा बनाम विस्तार: 'उच्च उतार-चढ़ाव' का अर्थ गिरता बाज़ार क्यों नहीं है](/hi/guides/direction-vs-width-market-temperament/) · [प्राइस इंडेक्स बनाम टोटल रिटर्न (TRI) और डिविडेंड यील्ड के जाल](/hi/guides/price-index-vs-tri-dividend-yield/) · [रोलिंग रिटर्न और SIP XIRR पूरी चित्र क्यों दिखाते हैं](/hi/guides/rolling-returns-and-sip-xirr/)
- **शब्दकोश पद:** [शिखर से गिरावट](/hi/glossary/#drawdown) · [शिखर से नीचे का वक्र](/hi/glossary/#underwater-curve)
