---
title: "बाज़ार के सर्वोत्तम और सबसे कमजोर दिन प्रायः साथ क्यों आते हैं"
slug: "cost-of-missing-best-days"
description: "बड़ी बढ़त और बड़ी गिरावट के दिन एक ही सप्ताहों में क्यों आते हैं, और पुराने आँकड़े क्या दिखाते हैं कि कुछ ही दिन दीर्घकालिक प्रतिफल को कैसे आकार देते हैं।"
canonical: "https://markets.fundyourfreedom.in/hi/guides/cost-of-missing-best-days/"
lang: "hi"
track: "Volatility & Risk"
terminal_section: "सर्वोत्तम दिन छूटने की लागत"
terminal_anchor: "/#missingBestGrid"
last_reviewed: "2026-12-09"
domain: "markets"
level: "applied"
prerequisites: ["arithmetic-vs-geometric-returns", "probability-plain-words", "samples-windows-overlap"]
also_covers: ["Volatility Clustering in Equities", "Market Timing Risk", "Best and Worst Trading Days"]
---

# बाज़ार के सर्वोत्तम और सबसे कमजोर दिन प्रायः साथ क्यों आते हैं

*इस मार्गदर्शिका को पढ़ने के बाद आप जान जाएँगे कि बड़ी बढ़त और बड़ी गिरावट के दिन एक ही सप्ताहों में क्यों आते हैं, और आँकड़े दीर्घकालिक प्रतिफल पर कुछ दिनों के प्रभाव के बारे में क्या दिखाते हैं।*

इमरान को वॉट्सऐप संदेश मिलता है: "कठिन सप्ताहों में बाहर निकल जाओ। शांत होने पर लौट आना।" यह सुनने में समझदारी लगता है। उसकी चचेरी बहन काव्या के पास मार्च 2020 के आँकड़े हैं और वह पूछती है, "सबसे अच्छे दिन कहाँ थे?"

---

## एक ही आँधी के दो छोर

**सबसे बड़ी गिरावटें और सबसे बड़ी बढ़तें बहुत पास-पास आ सकती हैं।** यहाँ 28 फरवरी से 17 अप्रैल 2020 के बीच निफ्टी 50 की चार सबसे बड़ी दैनिक गिरावटें और चार सबसे बड़ी दैनिक बढ़तें हैं। ये निफ्टी 50 मूल्य सूचकांक के दैनिक बंद स्तरों से हैं, जो हर व्यापारिक दिन के बंद की तुलना पिछले व्यापारिक दिन के बंद से करते हैं।

| चार सबसे बड़ी गिरावटें | चाल | चार सबसे बड़ी बढ़तें | चाल |
| --- | --- | --- | --- |
| 23 मार्च | −13.0% | 7 अप्रैल | +8.8% |
| 12 मार्च | −8.3% | 25 मार्च | +6.6% |
| 16 मार्च | −7.6% | 20 मार्च | +5.8% |
| 18 मार्च | −5.6% | 9 अप्रैल | +4.2% |

सभी आठ दिन लगभग छह सप्ताह के भीतर आए। सबसे कमजोर दिन, 23 मार्च, 20 मार्च की +5.8% बढ़त के ठीक अगले व्यापारिक दिन और 25 मार्च की +6.6% बढ़त से दो दिन पहले आया। सबसे अच्छे दिनों ने शांति की प्रतीक्षा नहीं की। वे उथल-पुथल के बीच ही आए।

यह एक घटना है, किसी नियम का प्रमाण नहीं। यह आगे दोहराएगा या नहीं, यह अवधि पर निर्भर करता है, जैसा अगला भाग बताता है।

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="सर्वोत्तम दिन छूटने का प्रभाव (2005–2026)">
  <title>सर्वोत्तम दिन छूटने का प्रभाव (2005–2026)</title>
  <desc>मात्र कुछ सर्वोत्तम व्यापारिक दिन छूट जाने से 21 वर्षों के चक्रवृद्धि लाभ पर पड़ने वाला प्रभाव (निफ्टी 50 टीआरआई, 2005–2026 आँकड़े)।</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="cost-of-missing-best-days-hi__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="cost-of-missing-best-days-hi__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="cost-of-missing-best-days-hi__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="cost-of-missing-best-days-hi__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="cost-of-missing-best-days-hi__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="cost-of-missing-best-days-hi__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#cost-of-missing-best-days-hi__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#cost-of-missing-best-days-hi__blurShadow)"/>
  </g>

  <g id="cost-of-missing-best-days-hi__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">सर्वोत्तम दिन छूटने का प्रभाव (2005–2026)</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B">लगभग 5,000 व्यापारिक दिनों में वार्षिक चक्रवृद्धि प्रतिफल (CAGR)</text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="405" y="370" width="119" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="464" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">13.67</text><text x="464" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">पूर्ण निवेशित रहे</text></g><g><rect x="653" y="443" width="119" height="347" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="712" y="423" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">11.31</text><text x="712" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">सर्वोत्तम 5 दिन छूटे</text></g><g><rect x="901" y="491" width="119" height="299" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.25s;"/><text x="960" y="471" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.50s;">9.75</text><text x="960" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">सर्वोत्तम 10 दिन छूटे</text></g><g><rect x="1149" y="647" width="119" height="143" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.60s;"/><text x="1208" y="627" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.85s;">4.68</text><text x="1208" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">सर्वोत्तम 30 दिन छूटे</text></g><g><rect x="1397" y="760" width="119" height="30" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.95s;"/><text x="1456" y="740" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:2.20s;">1</text><text x="1456" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">सर्वोत्तम 50 दिन छूटे</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">मात्र कुछ सर्वोत्तम व्यापारिक दिन छूट जाने से 21 वर्षों के चक्रवृद्धि लाभ पर पड़ने वाला प्रभाव (निफ्टी 50 टीआरआई, 2005–2026 आँकड़े)।</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## वे साथ क्यों चलते हैं

**अस्थिरता टिकती है।** व्यवहार में एक बड़ी चाल के बाद अगले दिनों या सप्ताहों में और बड़ी चालें आती हैं, और शांत चरण के बाद शांति। यह देखा गया पैटर्न है, जिसे अस्थिरता का गुच्छा बनना (Volatility clustering) कहते हैं, कोई नियम नहीं। इसका विवरण [दैनिक मानक विचलन मार्गदर्शिका](/hi/guides/daily-standard-deviation-sigma/) में है।

जब बड़ी चालें समूह में आती हैं, तो उनमें गिरावट और उछाल दोनों होते हैं। एक बड़ा दिन, ऊपर या नीचे, संकेत देता है कि और बड़े दिन पास हो सकते हैं। यह नहीं बताता कि उनकी दिशा क्या होगी।

---

## कुछ दिन क्या कर सकते हैं

**लंबी अवधियों में बहुत कम दिन परिणाम के बड़े भाग के लिए उत्तरदायी हो सकते हैं।** [अगस्त 2026 में द इकोनॉमिक टाइम्स में प्रकाशित एक विश्लेषण](https://economictimes.indiatimes.com/markets/stocks/news/miss-just-5-best-days-of-nifty-and-lose-big-how-21-year-data-from-2005-2026-shows-cost-of-timing-the-market/printarticle/133176030.cms) ने अप्रैल 2005 से जुलाई 2026 तक निफ्टी 50 *टोटल रिटर्न* सूचकांक को देखा — लगभग 21 वर्ष, या लगभग 5,000 व्यापारिक दिन।

| छूटे हुए दिन | वार्षिक प्रतिफल (CAGR) |
| --- | --- |
| कोई नहीं | 13.67% |
| सर्वोत्तम 5 | 11.31% |
| सर्वोत्तम 10 | 9.75% |
| सर्वोत्तम 30 | 4.68% |
| सर्वोत्तम 50 | 1.00% |

*इन आँकड़ों में लाभांश जुड़ा है। मूल्य सूचकांक की संख्याएँ कम होंगी, और ऊपर की 2020 तालिका मूल्य सूचकांक की है।*

सर्वोत्तम 50 दिन छूटने का अर्थ है कुल दिनों का लगभग 1% छूटना। वार्षिक प्रतिफल 13.67% से गिरकर लगभग 1% रह जाता है। ये आँकड़े एक पिछली अवधि और एक सूचकांक का वर्णन करते हैं और केवल प्रभाव दिखाने के लिए हैं।

---

## तालिका को सावधानी से पढ़ना

**यह तालिका पीछे मुड़कर बनाई गई है।** सर्वोत्तम दिन बाद में चुने गए हैं, और तालिका केवल एक पक्ष दिखाती है। सबसे कमजोर दिन छूटने पर परिणाम उसी तरह ऊपर भी जाता है। इसलिए यह तालिका यह नहीं दिखा सकती कि बाहर रहना उत्तम होता या भीतर, क्योंकि कोई भी वास्तविक निर्णय ऐसे समय-चयन पर निर्भर करेगा जिसे पहले कोई नहीं जान सकता।

**"शांति की प्रतीक्षा" गुच्छे से टकराती है।** 2020 के आँकड़ों में कई सर्वोत्तम दिन शांत अनुभव होने से पहले ही आ गए, इसलिए शांति आने तक वापसी का बड़ा भाग पहले ही हो चुका था।

**नमूना उत्तर निश्चित करता है।** अलग सूचकांक, अवधि या लाभांश विधि अलग आँकड़े देती है। यह मार्गदर्शिका अतीत बताती है और किसी को भीतर रहने या बाहर निकलने का निर्देश नहीं देती।

---

## संदेश पर वापसी

काव्या इमरान को मार्च 2020 की तालिका दिखाती है। "सबसे कमजोर दिन और सबसे अच्छे दिन एक ही पखवाड़े में थे।" इमरान सोचता है। "तो संदेश सुनने में ठीक लगता है, पर मुझे पहले से जानना होगा कि कौन-सा दिन कैसा होगा।"

काव्या कहती है, "और आँधी के बीच +8.8% वाला दिन भी बस और शोर ही लगता है।"

---

## याद रखने योग्य एक प्रश्न

*यदि सबसे अच्छे और सबसे कमजोर दिन एक साथ आ सकते हैं, तो पहले से उन्हें कौन अलग कर पाएगा?*

**सीधी बात:** ऐतिहासिक गुच्छे दिखाते हैं कि कठिन सप्ताहों में समय चुनना क्यों कठिन है; यह हर लक्ष्य या समय-सीमा के लिए कोई एक नियम नहीं है।

**टर्मिनल पर देखें:** [सर्वोत्तम दिन छूटने की लागत](/#missingBestGrid)

---

*यह मार्गदर्शिका केवल सामान्य शैक्षिक उद्देश्य के लिए है। यह पिछले बाज़ार आँकड़ों का वर्णन करती है और व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।*

### आगे पढ़ें

- **संबंधित मार्गदर्शिकाएँ:** [सामान्य शोर बनाम वास्तविक चाल: दैनिक मानक विचलन पढ़ना](/hi/guides/daily-standard-deviation-sigma/) · [शिखर से नीचे के वक्र और वर्ष के भीतर गिरावट: इक्विटी का प्रवेश मूल्य](/hi/guides/underwater-curves-intra-year-drawdowns/) · [रोलिंग रिटर्न और SIP XIRR पूरी चित्र क्यों दिखाते हैं](/hi/guides/rolling-returns-and-sip-xirr/)
- **शब्दकोश पद:** [अस्थिरता का गुच्छा](/hi/glossary/#volatility-clustering) · [टोटल रिटर्न इंडेक्स (TRI)](/hi/glossary/#tri)

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/cost-of-missing-best-days.hi.svg" alt="मार्च और अप्रैल 2020 के दौरान निफ्टी 50 की चार सबसे बड़ी गिरावटों और चार सबसे बड़ी बढ़तों की तुलना करने वाली तालिका।" loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>निफ्टी 50 की सबसे बड़ी दैनिक चालें छह सप्ताह की उथल-पुथल में ही आईं</figcaption>
</figure>
