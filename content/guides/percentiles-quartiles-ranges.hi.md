---
title: "पर्सेंटाइल, चतुर्थक और विस्तार"
slug: "percentiles-quartiles-ranges"
description: "‘विगत 10 वर्षों के 80% दिनों से अधिक’ का क्या अर्थ है, ऐतिहासिक आँकड़ों को चतुर्थक में कैसे बाँटा जाता है, और बाज़ार के परिणामों के विस्तार को कैसे समझें।"
canonical: "https://markets.fundyourfreedom.in/hi/guides/percentiles-quartiles-ranges/"
lang: "hi"
domain: "concepts"
track: "Statistics for Market Data"
level: "foundation"
prerequisites: []
also_covers: ["10-वर्षीय ऐतिहासिक पर्सेंटाइल", "अंतर-चतुर्थक विस्तार (IQR)", "इतिहास के समक्ष आज की स्थिति की तुलना"]
terminal_section: "मार्गदर्शिकाएँ"
terminal_anchor: "/guides/"
last_reviewed: "2026-12-10"
---

# पर्सेंटाइल, चतुर्थक और विस्तार

*इस मार्गदर्शिका के अंत तक, आप जान जाएँगे कि पर्सेंटाइल रैंक वास्तव में क्या बताती है, चतुर्थक किस प्रकार ऐतिहासिक आँकड़ों के फैलाव को विभाजित करते हैं, और रैंक को परिमाण समझे बिना विस्तार को कैसे पढ़ा जाए।*

दोपहर की चाय के समय, विक्रम अपने फ़ोन पर एक वित्तीय ऐप देखता है। "मूल्यांकन का एक पैमाना विगत दस वर्षों के 80वें पर्सेंटाइल पर है," वह कहता है। "क्या इसका अर्थ यह है कि बाज़ार 80% अधिक महँगा है?"

तान्या सिर हिलाती है। "नहीं। इसका सीधा सा अर्थ है कि विगत दैनिक आँकड़ों में से 80% आज के स्तर से नीचे थे।"

पर्सेंटाइल किसी पंक्ति में क्रम का स्थान है, मूल्य पर जुड़ा हुआ कोई प्रतिशत अधिशुल्क नहीं। इन दोनों को एक समझ लेने से सामान्य क्रम-निर्धारण भी व्यर्थ के डर में बदल जाता है।

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="100 ऐतिहासिक अवलोकनों का सांकेतिक वितरण">
  <title>100 ऐतिहासिक अवलोकनों का सांकेतिक वितरण</title>
  <desc>एक उदाहरण विस्तार में ऐतिहासिक अवलोकनों का चतुर्थक और पर्सेंटाइल में विभाजन।</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="percentiles-quartiles-ranges-hi__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="percentiles-quartiles-ranges-hi__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="percentiles-quartiles-ranges-hi__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="percentiles-quartiles-ranges-hi__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="percentiles-quartiles-ranges-hi__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="percentiles-quartiles-ranges-hi__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#percentiles-quartiles-ranges-hi__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#percentiles-quartiles-ranges-hi__blurShadow)"/>
  </g>

  <g id="percentiles-quartiles-ranges-hi__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">100 ऐतिहासिक अवलोकनों का सांकेतिक वितरण</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="405" y="580" width="119" height="210" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="464" y="560" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">16</text><text x="464" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">न्यूनतम से Q1 (निचला 25%)</text></g><g><rect x="653" y="528" width="119" height="262" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="712" y="508" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">20</text><text x="712" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Q1 से मध्यिका (IQR निचला)</text></g><g><rect x="901" y="475" width="119" height="315" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.25s;"/><text x="960" y="455" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.50s;">24</text><text x="960" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">मध्यिका से Q3 (IQR ऊपरी)</text></g><g><rect x="1149" y="449" width="119" height="341" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.60s;"/><text x="1208" y="429" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.85s;">26</text><text x="1208" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">Q3 से 80वाँ पर्सेंटाइल</text></g><g><rect x="1397" y="370" width="119" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.95s;"/><text x="1456" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:2.20s;">32</text><text x="1456" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">80वाँ पर्सेंटाइल से अधिकतम</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">एक उदाहरण विस्तार में ऐतिहासिक अवलोकनों का चतुर्थक और पर्सेंटाइल में विभाजन।</figcaption>
</figure>

## 100 दिनों की पंक्ति में खड़े होना

**पर्सेंटाइल आपको बताता है कि ऐतिहासिक अवलोकनों का कितना भाग किसी विशेष स्तर से नीचे रहा है।** कल्पना कीजिए कि बाज़ार के किसी भी आँकड़े के 100 दैनिक मानों को बाईं ओर सबसे छोटे से लेकर दाईं ओर सबसे बड़े क्रम में एक पंक्ति में खड़ा कर दिया गया है। उस पंक्ति का प्रत्येक स्थान एक पर्सेंटाइल है।

यदि आज का स्तर 80वें पर्सेंटाइल पर है, तो उन विगत 100 दिनों में से ठीक 80 दिनों में संख्याएँ आज से कम थीं, जबकि 20 दिनों में संख्याएँ अधिक थीं। यह केवल क्रम बताता है, दूरी या अंतर नहीं। 80वें पर्सेंटाइल पर स्थित शेयर सूचकांक अपने औसत से 80% महँगा नहीं होता; वह केवल उस नमूने के पाँच में से चार भागों से ऊपर स्थित होता है।

*जिज्ञासु पाठकों के लिए: 50वाँ पर्सेंटाइल ही मध्यिका (मीडियन) होता है। आधे ऐतिहासिक अवलोकन इसके नीचे रहते हैं और आधे इसके ऊपर।*

---

## इतिहास को चार भागों में बाँटना: चतुर्थक

**चतुर्थक किसी क्रमबद्ध आँकड़ों के समूह को तीन विभाजक बिंदुओं की सहायता से चार बराबर भागों में बाँटते हैं।** विश्लेषक चतुर्थक का उपयोग इसलिए करते हैं क्योंकि वे किसी एक असामान्य उतार या चढ़ाव से भटके बिना यह शीघ्र स्पष्ट कर देते हैं कि कोई संख्या असामान्य रूप से शांत है, सामान्य है, या अत्यधिक खिंची हुई है।

- **पहला चतुर्थक (Q1 या 25वाँ पर्सेंटाइल):** विगत अवलोकनों का एक-चौथाई भाग इस रेखा से नीचे था।
- **दूसरा चतुर्थक (Q2 या 50वाँ पर्सेंटाइल):** बीच का मान, जो पूरी तरह मध्यिका के समान है।
- **तीसरा चतुर्थक (Q3 या 75वाँ पर्सेंटाइल):** विगत अवलोकनों का तीन-चौथाई भाग इस रेखा से नीचे था।

यह समझने के लिए कि यह विभाजन कैसे कार्य करता है, यहाँ 100 दैनिक मूल्य-आय (P/E) मानों का एक काल्पनिक समूह दिया गया है (*केवल उदाहरणार्थ*):

| स्तर | मूल्य | अर्थ |
| --- | --- | --- |
| न्यूनतम | 12 | नमूने का सबसे निचला स्तर |
| 25वाँ पर्सेंटाइल (Q1) | 16 | विगत 25% दिन 16 पर या उससे नीचे थे |
| 50वाँ पर्सेंटाइल (मध्यिका) | 20 | विगत आधे दिन 20 से नीचे थे; आधे ऊपर |
| 75वाँ पर्सेंटाइल (Q3) | 24 | विगत 75% दिन 24 पर या उससे नीचे थे |
| अधिकतम | 32 | नमूने का उच्चतम स्तर |

---

## विस्तार और बीच का पचास प्रतिशत

**पूर्ण विस्तार दोनों चरम सीमाओं के बीच का अंतर होता है, जबकि अंतर-चतुर्थक विस्तार सामान्य जीवन के मध्य आधे हिस्से को दर्शाता है।** हमारी उदाहरण तालिका में कुल विस्तार 12 से 32 तक है, जो 20 अंकों का फैलाव है (32 − 12)। किंतु पूर्ण विस्तार घबराहट के किसी एक निचले स्तर या किसी अप्रत्याशित उछाल से सरलता से विकृत हो सकता है।

यह देखने के लिए कि सामान्य दिन कहाँ केंद्रित रहे, Q3 में से Q1 घटाएँ। इस उदाहरण में, अंतर-चतुर्थक विस्तार 8 अंक (24 − 16) है। यह 8 अंकों का गलियारा इतिहास के मध्य 50% दिनों को समेटे हुए है। यदि आज का स्तर 16 और 24 के बीच है, तो यह पूरी तरह उसी क्षेत्र के भीतर है जहाँ बाज़ार ने अपना आधा समय बिताया था।

---

## सघन केंद्र और फैले हुए छोर

**गिनती में पर्सेंटाइल समान दूरी पर बढ़ते हैं, किंतु उनके भीतर के वास्तविक आँकड़े केंद्र में घने होते हैं और किनारों पर बहुत दूर तक फैल जाते हैं।** 50वें पर्सेंटाइल से 60वें पर्सेंटाइल तक पहुँचने के लिए मात्र 1 अंक का छोटा सा बदलाव पर्याप्त हो सकता है। किंतु 89वें पर्सेंटाइल से 99वें पर्सेंटाइल तक जाने के लिए 6 अंकों की बड़ी छलांग लगानी पड़ सकती है।

पर्सेंटाइल यह बताता है कि कोई आँकड़ा कितना दुर्लभ है, यह नहीं कि वह अपने निकटवर्ती मान से कितने रुपये या कितने अंक दूर है।

---

## जहाँ पर्सेंटाइल और विस्तार भटका सकते हैं

- **स्थान (रैंक) का अर्थ विस्तार नहीं होता।** 80वें पर्सेंटाइल से 90वें पर्सेंटाइल पर जाने का अर्थ यह नहीं है कि मूल्यांकन 10% बढ़ गया। इसका केवल यह अर्थ है कि इतिहास का एक और भाग पार हो गया, भले ही वास्तविक संख्या में बहुत कम परिवर्तन हुआ हो।
- **अवलोकन की समय-सीमा ही रैंक निश्चित करती है।** जो आँकड़ा 3 वर्ष की शांत अवधि में 85वें पर्सेंटाइल पर आता है, वही भारी गिरावटों और उछालों वाले 10 वर्ष की अवधि में 55वें पर्सेंटाइल पर दिखाई दे सकता है।
- **इतिहास कोई अंतिम सीमा नहीं है।** 95वें पर्सेंटाइल तक पहुँचने का अर्थ यह नहीं है कि संख्या और ऊपर नहीं जा सकती। यह केवल उस चुने हुए नमूने के भीतर घटी घटनाओं का विवरण है, भविष्य की सीमाओं का निर्धारण नहीं।
- **सघन जमाव दृष्टि को भ्रमित करते हैं।** क्योंकि बाज़ार के आँकड़े प्रायः एक मध्य क्षेत्र के आसपास बने रहते हैं, इसलिए दर्जनों दैनिक मान लगभग समान होकर भी कई पर्सेंटाइल श्रेणियों में फैल सकते हैं।

---

## चाय के विराम पर वापसी

विक्रम अपने फ़ोन की स्क्रीन पर बनी तालिका को देखता है। "तो 80वें पर्सेंटाइल पर होने का केवल इतना अर्थ है कि इतिहास के पाँच में से चार दिन आज से कम मान वाले थे।"

तान्या चाय की चुस्की लेती है। "उचित समझे। यह बताता है कि आज का दिन पंक्ति में कहाँ खड़ा है, यह नहीं कि बाज़ार में 80% की भारी गिरावट आने वाली है।"

---

## याद रखने योग्य एक प्रश्न

*जब कोई चार्ट किसी अत्यधिक उच्च या निम्न पर्सेंटाइल को दिखाए, तो पूछिए: वह कितने पुराने आँकड़ों पर आधारित है, और मध्यिका से उसका वास्तविक संख्यात्मक अंतर कितना है?*

**सीधी बात:** पर्सेंटाइल रैंक इस बात का मूल्यवान ऐतिहासिक दृष्टिकोण देते हैं कि आज का दिन विगत समय की तुलना में कहाँ ठहरता है, किंतु वे यह नहीं बता सकते कि ये स्वरूप आगे भी बने रहेंगे या कोई उच्च स्तर वहीं से लौटेगा अथवा और ऊपर चढ़ेगा।

---

## अपनी समझ परखें

**1. यदि बाज़ार मूल्यांकन का कोई पैमाना वर्तमान में विगत 10 वर्षों के 75वें पर्सेंटाइल पर है, तो इसका स्पष्ट अर्थ क्या है?**

- **A.** बाज़ार अपने ऐतिहासिक उचित मूल्य से 75% ऊपर है।
- **B.** 10-वर्षीय नमूने के 75% दैनिक अवलोकन आज के स्तर के बराबर या उससे नीचे थे।
- **C.** कल इस पैमाने के गिरने की 75% गणितीय संभावना है।
- **D.** विगत दशक के दौरान इस पैमाने में 75 अंकों की वृद्धि हुई है।

<details><summary>उत्तर देखें</summary>

**B. 10-वर्षीय नमूने के 75% दैनिक अवलोकन आज के स्तर के बराबर या उससे नीचे थे।** — पर्सेंटाइल केवल एक क्रमसूचक स्थान है जो यह दर्शाता है कि ऐतिहासिक अवलोकनों का कितना अनुपात दिए गए स्तर पर या उससे नीचे रहा। यह प्रतिशत अधिशुल्क या भविष्य की संभावनाओं को नहीं मापता।

</details>

**2. अंतर-चतुर्थक विस्तार (IQR) के भीतर ऐतिहासिक अवलोकनों का कौन-सा भाग सम्मिलित होता है?**

- **A.** सभी दर्ज मानों का निचला 25%
- **B.** सभी दर्ज मानों का शीर्ष 25%
- **C.** Q1 और Q3 के बीच के मध्य 50% मान
- **D.** न्यूनतम और अधिकतम के बीच का संपूर्ण 100% फैलाव

<details><summary>उत्तर देखें</summary>

**C. Q1 और Q3 के बीच के मध्य 50% मान** — अंतर-चतुर्थक विस्तार (IQR) 25वें पर्सेंटाइल (Q1) और 75वें पर्सेंटाइल (Q3) के बीच की दूरी को मापता है, जिसमें सभी अवलोकनों का मध्य 50% भाग आता है।

</details>

**3. 50वें से 60वें पर्सेंटाइल तक जाने में 89वें से 99वें पर्सेंटाइल की तुलना में प्रायः छोटा संख्यात्मक अंतर क्यों होता है?**

- **A.** पर्सेंटाइल दूरी के बजाय क्रम को मापते हैं, और वास्तविक आँकड़े केंद्र के आसपास अत्यधिक सघन होते हैं।
- **B.** ब्याज दरें या महँगाई दर बढ़ने पर पर्सेंटाइल विकृत हो जाते हैं।
- **C.** गणितीय रूप से आवश्यक है कि 50वाँ पर्सेंटाइल 99वें पर्सेंटाइल के मान का ठीक आधा हो।
- **D.** चतुर्थक की गणना से बड़े व्यापार की मात्रा वाले दिन स्वतः बाहर हो जाते हैं।

<details><summary>उत्तर देखें</summary>

**A. पर्सेंटाइल दूरी के बजाय क्रम को मापते हैं, और वास्तविक आँकड़े केंद्र के आसपास अत्यधिक सघन होते हैं।** — क्योंकि अधिकांश वास्तविक आँकड़ों में मान मध्यिका के आसपास सघन रूप से एकत्र होते हैं, इसलिए छोटे संख्यात्मक अंतर भी मध्य में कई पर्सेंटाइल पार कर लेते हैं, जबकि बाहरी छोरों पर बहुत बड़े अंतर की आवश्यकता होती है।

</details>

---

*यह मार्गदर्शिका केवल सामान्य शैक्षिक उद्देश्य के लिए है। यह बाज़ार और आर्थिक आँकड़ों की कार्यप्रणाली समझाती है और व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।*

### आगे पढ़ें

- **संबंधित मार्गदर्शिकाएँ:** [Why Rolling Returns and SIP XIRR Give a Fuller Picture](/hi/guides/rolling-returns-and-sip-xirr/) · [How to Read Historical Ranges Without Turning Them Into Forecasts](/hi/guides/reading-historical-ranges/) · [Budgets, RBI Meetings, and Elections: How the Market Behaved Around Them](/hi/guides/budgets-rbi-elections-market-behaviour/)
- **शब्दावली:** [पर्सेंटाइल](/hi/glossary/#percentile) · [चतुर्थक](/hi/glossary/#quartile) · [मध्यिका](/hi/glossary/#median) · [अंतर-चतुर्थक विस्तार (IQR)](/hi/glossary/#interquartile-range) · [विस्तार](/hi/glossary/#range)
