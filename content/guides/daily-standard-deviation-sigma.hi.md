---
title: "सामान्य शोर बनाम वास्तविक चाल: दैनिक मानक विचलन पढ़ना"
slug: "daily-standard-deviation-sigma"
description: "दैनिक मानक विचलन की सहायता से कैसे परखें कि किसी दिन की चाल सामान्य है या असामान्य, और यह उत्तर हालिया अस्थिरता के साथ क्यों बदलता है।"
canonical: "https://markets.fundyourfreedom.in/hi/guides/daily-standard-deviation-sigma/"
lang: "hi"
track: "Foundations"
terminal_section: "बंद स्तर"
terminal_anchor: "/#hero-quote"
last_reviewed: "2026-12-09"
domain: "markets"
level: "core"
prerequisites: ["average-median-mode", "probability-plain-words", "spread-and-standard-deviation", "bell-curve-normal-distribution"]
also_covers: ["1-Sigma Daily Move", "Market Noise vs Significant Move", "Daily Return Volatility"]
---

# सामान्य शोर बनाम वास्तविक चाल: दैनिक मानक विचलन पढ़ना

*इस मार्गदर्शिका को पढ़ने के बाद आप जान जाएँगे कि "सामान्य" दैनिक चाल कितनी बड़ी होती है, कोई दिन कब असामान्य होता है, और बाज़ार के स्वभाव के साथ यह उत्तर क्यों बदलता है।*

ईशा अपना ऐप खोलती है और देखती है कि निफ्टी एक ही दिन में 1.8% गिर गया। उसका वॉट्सऐप समूह शीघ्र भर जाता है। एक मित्र लिखता है, "क्रैश!" दूसरा लिखता है, "शांत रहो, यह बस सामान्य मंगलवार है।"

कौन ठीक कह रहा है? इसका उत्तर इस बात पर निर्भर करता है कि इस समय एक सामान्य दिन कैसा दिखता है।

---

## एक दिन का सामान्य आकार

**मानक विचलन (SD) मोटे तौर पर किसी दैनिक चाल का सामान्य आकार है, दिशा को छोड़े बिना देखे।** बाज़ार में इसे σ (सिग्मा) लिखा जाता है। यदि निफ्टी का दैनिक SD 1% है, तो एक सामान्य दिन लगभग 1% ऊपर या नीचे चलता है। यह एक पैमाना है, कोई सीमा नहीं।

हम सरलता के लिए 1% को गोल संख्या मान लेते हैं (*केवल उदाहरण के लिए*)। देखिए जैसे-जैसे हम पैमाना बदलते हैं, उसी 1.8% की गिरावट का अर्थ कैसे बदलता है — यही इस मार्गदर्शिका का मुख्य विचार है।

*जिज्ञासु पाठकों के लिए: SD हर दिन की चाल और औसत चाल के अंतर के वर्ग के औसत का वर्गमूल है। जब औसत दैनिक चाल शून्य के पास हो — जो प्रायः होती है — तो यह "सामान्य चाल" से बहुत मेल खाता है।*

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="दैनिक चाल और सिग्मा पैमाना (1% SD आधार)">
  <title>दैनिक चाल और सिग्मा पैमाना (1% SD आधार)</title>
  <desc>दैनिक चाल की मानक विचलन से तुलना: लगभग 68% दिन ±1 SD के भीतर रहते हैं, जबकि ईशा का −1.8% उतार 1 और 2 SD के बीच बैठता है।</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="daily-standard-deviation-sigma-hi__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="daily-standard-deviation-sigma-hi__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#0F766E" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#0F766E" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="daily-standard-deviation-sigma-hi__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="daily-standard-deviation-sigma-hi__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="daily-standard-deviation-sigma-hi__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="daily-standard-deviation-sigma-hi__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#daily-standard-deviation-sigma-hi__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#daily-standard-deviation-sigma-hi__blurShadow)"/>
  </g>

  <g id="daily-standard-deviation-sigma-hi__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="168" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">दैनिक चाल और सिग्मा पैमाना (1% SD आधार)</text>
    <text x="960" y="218" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <polygon points="376.7,765.3 409.1,762.4 441.5,758.0 473.9,751.5 506.3,742.4 538.7,729.8 571.1,713.2 603.5,691.8 635.9,665.3 668.3,633.6 700.7,597.3 733.1,557.3 765.6,515.3 798.0,473.2 830.4,433.7 862.8,399.4 895.2,372.7 927.6,355.8 960.0,350.0 992.4,355.8 1024.8,372.7 1057.2,399.4 1089.6,433.7 1122.0,473.2 1154.4,515.3 1186.9,557.3 1219.3,597.3 1251.7,633.6 1284.1,665.3 1316.5,691.8 1348.9,713.2 1381.3,729.8 1413.7,742.4 1446.1,751.5 1478.5,758.0 1510.9,762.4 1543.3,765.3 1543.3,770.0 376.7,770.0" fill="#3730A3" fill-opacity="0.10" class="svga-late" style="animation-delay:0.4s;"/>
    <polygon points="571.1,713.2 592.7,699.5 614.3,683.5 635.9,665.3 657.5,644.7 679.1,622.0 700.7,597.3 722.3,571.0 744.0,543.4 765.6,515.3 787.2,487.1 808.8,459.6 830.4,433.7 852.0,410.1 873.6,389.5 895.2,372.7 916.8,360.2 938.4,352.6 960.0,350.0 981.6,352.6 1003.2,360.2 1024.8,372.7 1046.4,389.5 1068.0,410.1 1089.6,433.7 1111.2,459.6 1132.8,487.1 1154.4,515.3 1176.0,543.4 1197.7,571.0 1219.3,597.3 1240.9,622.0 1262.5,644.7 1284.1,665.3 1305.7,683.5 1327.3,699.5 1348.9,713.2 1348.9,770.0 571.1,770.0" fill="#C2410C" fill-opacity="0.16" class="svga-late" style="animation-delay:0.75s;"/>
    <polygon points="765.6,515.3 776.4,501.1 787.2,487.1 798.0,473.2 808.8,459.6 819.6,446.4 830.4,433.7 841.2,421.5 852.0,410.1 862.8,399.4 873.6,389.5 884.4,380.6 895.2,372.7 906.0,365.9 916.8,360.2 927.6,355.8 938.4,352.6 949.2,350.6 960.0,350.0 970.8,350.6 981.6,352.6 992.4,355.8 1003.2,360.2 1014.0,365.9 1024.8,372.7 1035.6,380.6 1046.4,389.5 1057.2,399.4 1068.0,410.1 1078.8,421.5 1089.6,433.7 1100.4,446.4 1111.2,459.6 1122.0,473.2 1132.8,487.1 1143.6,501.1 1154.4,515.3 1154.4,770.0 765.6,770.0" fill="#0F766E" fill-opacity="0.24" class="svga-late" style="animation-delay:1.1s;"/>
    <line x1="960.0" y1="335.0" x2="960.0" y2="770.0" stroke="#64748B" stroke-width="2.5" stroke-dasharray="8 8"/>
    <text x="960.0" y="318.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="24" font-weight="800" fill="#1E293B">Mean (μ)</text>
    <polyline points="260.0,769.4 271.7,769.2 283.3,769.0 295.0,768.8 306.7,768.5 318.3,768.2 330.0,767.8 341.7,767.3 353.3,766.8 365.0,766.1 376.7,765.3 388.3,764.4 400.0,763.4 411.7,762.1 423.3,760.7 435.0,759.0 446.7,757.1 458.3,754.9 470.0,752.4 481.7,749.6 493.3,746.4 505.0,742.8 516.7,738.8 528.3,734.3 540.0,729.3 551.7,723.7 563.3,717.6 575.0,710.9 586.7,703.5 598.3,695.5 610.0,686.9 621.7,677.6 633.3,667.6 645.0,656.9 656.7,645.6 668.3,633.6 680.0,621.1 691.7,607.9 703.3,594.3 715.0,580.1 726.7,565.6 738.3,550.7 750.0,535.6 761.7,520.4 773.3,505.1 785.0,489.9 796.7,474.9 808.3,460.2 820.0,445.9 831.7,432.2 843.3,419.2 855.0,407.0 866.7,395.7 878.3,385.5 890.0,376.4 901.7,368.5 913.3,361.9 925.0,356.7 936.7,353.0 948.3,350.8 960.0,350.0 971.7,350.8 983.3,353.0 995.0,356.7 1006.7,361.9 1018.3,368.5 1030.0,376.4 1041.7,385.5 1053.3,395.7 1065.0,407.0 1076.7,419.2 1088.3,432.2 1100.0,445.9 1111.7,460.2 1123.3,474.9 1135.0,489.9 1146.7,505.1 1158.3,520.4 1170.0,535.6 1181.7,550.7 1193.3,565.6 1205.0,580.1 1216.7,594.3 1228.3,607.9 1240.0,621.1 1251.7,633.6 1263.3,645.6 1275.0,656.9 1286.7,667.6 1298.3,677.6 1310.0,686.9 1321.7,695.5 1333.3,703.5 1345.0,710.9 1356.7,717.6 1368.3,723.7 1380.0,729.3 1391.7,734.3 1403.3,738.8 1415.0,742.8 1426.7,746.4 1438.3,749.6 1450.0,752.4 1461.7,754.9 1473.3,757.1 1485.0,759.0 1496.7,760.7 1508.3,762.1 1520.0,763.4 1531.7,764.4 1543.3,765.3 1555.0,766.1 1566.7,766.8 1578.3,767.3 1590.0,767.8 1601.7,768.2 1613.3,768.5 1625.0,768.8 1636.7,769.0 1648.3,769.2 1660.0,769.4" fill="none" stroke="#0F766E" stroke-width="6" stroke-linecap="round" pathLength="1" class="svga-ma" style="animation-duration:2.0s;"/>
    <line x1="260.0" y1="770.0" x2="1660.0" y2="770.0" stroke="#1E293B" stroke-width="3.5"/>
    <line x1="376.7" y1="770.0" x2="376.7" y2="784.0" stroke="#64748B" stroke-width="2.5"/><text x="376.7" y="818.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="700" fill="#1E293B">-3σ</text><line x1="571.1" y1="770.0" x2="571.1" y2="784.0" stroke="#64748B" stroke-width="2.5"/><text x="571.1" y="818.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="700" fill="#1E293B">-2σ</text><line x1="765.6" y1="770.0" x2="765.6" y2="784.0" stroke="#64748B" stroke-width="2.5"/><text x="765.6" y="818.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="700" fill="#1E293B">-1σ</text><line x1="960.0" y1="770.0" x2="960.0" y2="784.0" stroke="#64748B" stroke-width="2.5"/><text x="960.0" y="818.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="700" fill="#1E293B">Mean</text><line x1="1154.4" y1="770.0" x2="1154.4" y2="784.0" stroke="#64748B" stroke-width="2.5"/><text x="1154.4" y="818.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="700" fill="#1E293B">+1σ</text><line x1="1348.9" y1="770.0" x2="1348.9" y2="784.0" stroke="#64748B" stroke-width="2.5"/><text x="1348.9" y="818.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="700" fill="#1E293B">+2σ</text><line x1="1543.3" y1="770.0" x2="1543.3" y2="784.0" stroke="#64748B" stroke-width="2.5"/><text x="1543.3" y="818.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="700" fill="#1E293B">+3σ</text>
    <g class="svga-late" style="animation-delay:1.4s;">
      <rect x="330" y="868" width="360" height="62" rx="14" fill="#0F766E" fill-opacity="0.14"/>
      <text x="510" y="908" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="800" fill="#0F766E">±1σ · 68.3%</text>
      <rect x="780" y="868" width="360" height="62" rx="14" fill="#C2410C" fill-opacity="0.14"/>
      <text x="960" y="908" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="800" fill="#C2410C">±2σ · 95.4%</text>
      <rect x="1230" y="868" width="360" height="62" rx="14" fill="#3730A3" fill-opacity="0.12"/>
      <text x="1410" y="908" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="800" fill="#3730A3">±3σ · 99.7%</text>
    </g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">दैनिक चाल की मानक विचलन से तुलना: लगभग 68% दिन ±1 SD के भीतर रहते हैं, जबकि ईशा का −1.8% उतार 1 और 2 SD के बीच बैठता है।</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## आश्चर्य मापने का पैमाना

**एक सरल नियम: लगभग तीन में से दो दिन एक SD के भीतर और लगभग 20 में से 19 दिन दो SD के भीतर रहते हैं।** 1% SD पर, एक सामान्य घंटी वक्र कहेगा:

- लगभग 68% दिन ±1% के भीतर चलते हैं।
- लगभग 95% दिन ±2% के भीतर चलते हैं।
- केवल लगभग 0.3% दिन — वर्ष में एक से भी कम — ±3% से बाहर जाते हैं।

एक वर्ष में लगभग 252 व्यापारिक दिन होते हैं, इसलिए 2 SD से बड़ी चाल वर्ष में लगभग 11 या 12 बार दिख सकती है। ये "चर्चित" दिन हैं, और सीमित संख्या में सामान्य हैं।

किसी दिन को परखने के लिए चाल को SD से भाग दें। ईशा की 1.8% गिरावट 1.8 SD है। इतने बड़े आकार की चाल, ऊपर या नीचे, लगभग 14 दिनों में एक बार आती है। यह बड़ा दिन है, पर दुर्लभ नहीं।

---

## आप कौन-सा आधार देख रहे हैं?

**वही चाल एक महीने में सामान्य और दूसरे में चौंकाने वाली हो सकती है।** महत्वपूर्ण यह है कि वर्तमान दिनों का SD क्या रहा है, इसलिए आपको चुनना होता है कि कितना पीछे देखें। टर्मिनल के बंद स्तर कार्ड पर सिग्मा पट्टी पिछले एक वर्ष (लगभग 252 सत्रों) को देखती है। यहाँ हम इसकी तुलना एक छोटी अवधि — पिछले 20 व्यापारिक दिन, लगभग एक महीना — से करते हैं (*केवल उदाहरण के लिए*)।

| हालिया बाज़ार का स्वभाव | पिछले 20 दिनों का SD | ईशा का −1.8% दिन बनता है |
| --- | --- | --- |
| शांत महीना | 0.6% | 3 SD: अत्यंत असामान्य |
| अस्थिर महीना | 1.5% | 1.2 SD: एक सामान्य दिन |

इसलिए "क्या वह बड़ी चाल थी?" का कोई उत्तर नहीं जब तक आप न पूछें "किसकी तुलना में बड़ी?" कोई दूसरी अवधि, जैसे 60 दिन, फिर एक अलग उत्तर दे सकती है।

---

## यह कहाँ भ्रमित कर सकता है

**वास्तविक बाज़ार आदर्श घंटी वक्र नहीं होते।** दैनिक प्रतिफलों में "[भारी पूँछ](/hi/glossary/#fat-tails)" होती है: घंटी वक्र के अनुमान से कहीं अधिक शांत दिन और कहीं अधिक बड़े झटके। इसलिए 3 SD वाला दिन वर्ष में एक बार से अधिक आ सकता है, और ये पट्टियाँ बड़े आश्चर्यों को कम आँकती हैं।

**SD स्थिर नहीं रहता।** अस्थिरता गुच्छों में आती है: शांत दिनों के बाद प्रायः शांत दिन और अस्थिर दिनों के बाद अस्थिर दिन आते हैं। यदि बाज़ार का स्वभाव अभी कुछ समय पहले बदला हो, तो लंबा औसत भ्रमित कर सकता है।

**SD दिशा नहीं देखता।** +2% और −2% दिन एक जैसे गिने जाते हैं। कई अवधियों में गिरावटें बढ़त से अधिक तेज़ रही हैं, इसलिए नीचे की ओर झटका SD के अनुमान से भारी हो सकता है। यह सामान्य पैटर्न है, कोई नियम नहीं।

**एक दिन का SD धीमी फिसलन छोड़ देता है।** 0.7%, 0.8%, 0.6% और 0.9% की चार छोटी गिरावटें 1% SD के सामने अलग-अलग सामान्य लगती हैं, पर मिलकर लगभग 3% हो जाती हैं (*काल्पनिक संख्याएँ*)। दिनों को अलग-अलग देखें, पर उन्हें जोड़कर भी देखें।

SD वार्षिक अस्थिरता और इंडिया VIX से कैसे जुड़ता है, इसके लिए देखें [इंप्लाइड बनाम रियलाइज़्ड वोलैटिलिटी](/hi/guides/implied-vs-realised-volatility-india-vix/)।

---

## समूह संदेश पर वापसी

ईशा पिछले 20 दिन देखती है। दैनिक चालें अधिकतर छोटी, लगभग 0.6% के पास रही हैं। 1.8% की गिरावट सामान्य आकार का तीन गुना है। वह उत्तर लिखती है: "क्रैश नहीं है, पर इस महीने की तुलना में यह वास्तविक झटका है। देखते हैं अगले कुछ दिन भी बड़े रहते हैं या नहीं।"

मित्र सहमति का संकेत भेजता है। वही −1.8% शांत महीने में झटका और अस्थिर महीने में सामान्य दिन होता है। दोनों मित्र अलग-अलग आधार से ठीक कह रहे थे।

---

## याद रखने योग्य एक प्रश्न

*किसकी तुलना में बड़ा: पिछला महीना, पिछला वर्ष, या पूरा इतिहास?*

**सीधी बात:** दैनिक SD बताता है कि पिछली किसी अवधि की तुलना में आज का दिन कितना असामान्य है। यह यह नहीं बता सकता कि कल बाज़ार ऊपर जाएगा या नीचे, या कोई असामान्य दिन किसी बड़े बदलाव का आरंभ है।

**टर्मिनल पर देखें:** [बंद स्तर](/#hero-quote)

---

*यह मार्गदर्शिका केवल सामान्य शैक्षिक उद्देश्य के लिए है। यह बताती है कि बाज़ार की चाल कैसे मापी जाती है और यह व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।*

### आगे पढ़ें

- **संबंधित मार्गदर्शिकाएँ:** [इंप्लाइड बनाम रियलाइज़्ड वोलैटिलिटी: इंडिया VIX वास्तव में क्या मापता है](/hi/guides/implied-vs-realised-volatility-india-vix/)
- **शब्दकोश पद:** [मानक विचलन](/hi/glossary/#standard-deviation) · [भारी पूँछ](/hi/glossary/#fat-tails) · [रियलाइज़्ड वोलैटिलिटी](/hi/glossary/#realised-volatility)

<figure class="fyf-guide-visual">
  <img src="/guides/assets/svgs/daily-standard-deviation-sigma.hi.svg" alt="घंटी का वक्र जो दैनिक बाज़ार चाल दर्शाता है जहाँ 68% दिन ±1 सिग्मा में रहते हैं और 1.8% की चाल 1 सिग्मा से बाहर होती है।" loading="lazy" width="1200" height="630" style="width:100%;height:auto;border-radius:8px;">
  <figcaption>1% मानक विचलन आधार के विरुद्ध दैनिक उतार-चढ़ाव को समझना</figcaption>
</figure>
