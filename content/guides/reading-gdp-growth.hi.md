---
title: "सकल घरेलू उत्पाद (GDP) को कैसे समझें: वास्तविक बनाम नाममात्र, GVA और वृद्धि दरें"
slug: "reading-gdp-growth"
description: "GDP क्या मापता है, कैसे वास्तविक वृद्धि नाममात्र की वृद्धि से मूल्यवृद्धि को अलग करती है, GVA आपूर्ति को कैसे दर्शाता है, और त्रैमासिक आर्थिक आँकड़ों को कैसे पढ़ना चाहिए।"
canonical: "https://markets.fundyourfreedom.in/hi/guides/reading-gdp-growth/"
lang: "hi"
domain: "data"
track: "Growth and Activity"
level: "applied"
prerequisites: []
also_covers: ["वास्तविक GDP बनाम नाममात्र GDP", "सकल मूल्य वर्धन (GVA) की समझ", "त्रैमासिक बनाम वार्षिक GDP के आँकड़े"]
terminal_section: "आर्थिक वृद्धि"
terminal_anchor: "/economy/"
last_reviewed: "2026-12-11"
---

# सकल घरेलू उत्पाद (GDP) को कैसे समझें: वास्तविक बनाम नाममात्र, GVA और वृद्धि दरें

*इस मार्गदर्शिका के अंत तक, आप जान जाएँगे कि सकल घरेलू उत्पाद में क्या गिना जाता है, वास्तविक वृद्धि नाममात्र की वृद्धि से अलग क्यों होती है, GVA उत्पादन से कैसे जुड़ता है, और त्रैमासिक GDP की सुर्खियों को उचित तरीके से कैसे समझें।*

शाम की चाय पर देव एक शीर्षक की ओर संकेत करता है: "इस वर्ष अर्थव्यवस्था में 10% का विस्तार!" मीरा उस लेख पर दृष्टि डालती है। "नीचे लिखे छोटे अक्षरों को देखो। यह नाममात्र की वृद्धि है। वास्तविक आँकड़ा तो 6% का है।" देव हाथ में चाय का गिलास लिए रुक जाता है। "क्या हमने सचमुच 10% अधिक वस्तुओं का उत्पादन किया है, या फिर केवल उन पर लिखे मूल्य बढ़ गए हैं?"

वृद्धि का एक ही मुख्य प्रतिशत दो पूरी तरह से अलग वास्तविकताओं को दर्शा सकता है: वास्तव में अधिक उत्पादन, या फिर उसी पुराने उत्पादन पर बढ़े हुए भाव।

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="उत्पादन से वास्तविक GDP तक">
  <title>उत्पादन से वास्तविक GDP तक</title>
  <desc>विभिन्न क्षेत्रों के उत्पादन से लेकर शुद्ध करों के माध्यम से वास्तविक आर्थिक उत्पादन तक का प्रवाह।</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="reading-gdp-growth-hi__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="reading-gdp-growth-hi__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#3730A3" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#3730A3" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="reading-gdp-growth-hi__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="reading-gdp-growth-hi__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="reading-gdp-growth-hi__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="reading-gdp-growth-hi__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#reading-gdp-growth-hi__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#reading-gdp-growth-hi__blurShadow)"/>
  </g>

  <g id="reading-gdp-growth-hi__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="172" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">उत्पादन से वास्तविक GDP तक</text>
    <text x="960" y="226" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.40s;"><rect x="200" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><circle cx="375" cy="362" r="32" fill="#0F766E"/><text x="375" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">1</text><text x="375" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">विभिन्न क्षेत्रों</text><text x="375" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">का उत्पादन</text><text x="375" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">खेत, कारखाने और सेवा</text><text x="375" y="573" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">क्षेत्र कुल बिक्री में से</text><text x="375" y="603" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">मध्यवर्ती लागत घटाकर सकल</text><text x="375" y="633" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">मूल्य वर्धन (GVA) तैयार</text><text x="375" y="663" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">करते हैं।</text></g><line x1="556" y1="580" x2="584" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.60s;"/><polygon points="584,580 572,571 572,589" fill="#64748B" class="svga-late" style="animation-delay:0.60s;"/><g class="svga-btn" style="animation-delay:0.75s;"><rect x="590" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#3730A3" stroke-width="3"/><circle cx="765" cy="362" r="32" fill="#3730A3"/><text x="765" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">2</text><text x="765" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">शुद्ध उत्पाद कर</text><text x="765" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">वस्तुओं और सेवाओं पर</text><text x="765" y="545" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">जुटाए गए अप्रत्यक्ष करों</text><text x="765" y="575" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">को जोड़ें, फिर सरकार</text><text x="765" y="605" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">द्वारा दी गई सब्सिडी</text><text x="765" y="635" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">घटाएँ।</text></g><line x1="946" y1="580" x2="974" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.95s;"/><polygon points="974,580 962,571 962,589" fill="#64748B" class="svga-late" style="animation-delay:0.95s;"/><g class="svga-btn" style="animation-delay:1.10s;"><rect x="980" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><circle cx="1155" cy="362" r="32" fill="#C2410C"/><text x="1155" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">3</text><text x="1155" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">नाममात्र GDP</text><text x="1155" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">प्राप्त हुआ यह आँकड़ा आज</text><text x="1155" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">के प्रचलित बाज़ार भावों</text><text x="1155" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">पर मापा गया देश का कुल</text><text x="1155" y="617" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">व्यय है।</text></g><line x1="1336" y1="580" x2="1364" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:1.30s;"/><polygon points="1364,580 1352,571 1352,589" fill="#64748B" class="svga-late" style="animation-delay:1.30s;"/><g class="svga-btn" style="animation-delay:1.45s;"><rect x="1370" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#DC2626" stroke-width="3"/><circle cx="1545" cy="362" r="32" fill="#DC2626"/><text x="1545" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">4</text><text x="1545" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">वास्तविक GDP</text><text x="1545" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">स्थिर आधार मूल्यों पर</text><text x="1545" y="545" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">वास्तविक उत्पादन वृद्धि</text><text x="1545" y="575" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">जानने के लिए GDP डिफ्लेटर</text><text x="1545" y="605" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">की सहायता से महँगाई का</text><text x="1545" y="635" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">प्रभाव हटाएँ।</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">विभिन्न क्षेत्रों के उत्पादन से लेकर शुद्ध करों के माध्यम से वास्तविक आर्थिक उत्पादन तक का प्रवाह।</figcaption>
</figure>

## राष्ट्रीय टोकरी की गणना

**सकल घरेलू उत्पाद (GDP) किसी देश की सीमाओं के भीतर एक निश्चित समय में उत्पादित सभी अंतिम वस्तुओं और सेवाओं का कुल मौद्रिक मूल्य है।** यह व्यय पक्ष से अर्थव्यवस्था के आकार को मापता है: परिवारों ने क्या उपभोग किया, व्यवसायों ने कितना निवेश किया, सरकार ने क्या व्यय किया, साथ ही कुल निर्यात में से आयात घटाकर।

इसमें केवल अंतिम उत्पाद ही गिने जाते हैं। यदि एक टायर निर्माता किसी कार निर्माता को रबर बेचता है, तो टायर की बिक्री और पूरी कार दोनों को गिनने से रबर की दोहरी गणना हो जाएगी। GDP में कार को तभी गिना जाता है जब वह अंतिम उपभोक्ता को बेची जाती है।

---

## वास्तविक बनाम नाममात्र: मूल्यवृद्धि के प्रभाव को हटाना

**नाममात्र GDP उत्पादन का मूल्यांकन आज के प्रचलित बाज़ार भाव पर करता है, जबकि वास्तविक GDP वास्तविक मात्रा को अलग से समझने के लिए एक स्थिर आधार-वर्ष के मूल्यों पर उत्पादन को मापता है।** यदि कोई अर्थव्यवस्था ₹500 प्रति शर्ट की गणना से 100 शर्ट बनाती है, तो उसका GDP ₹50,000 होगा (*केवल उदाहरण के लिए*)। यदि अगले वर्ष वह फिर से वही 100 शर्ट बनाती है किंतु महँगाई के कारण मूल्य ₹550 हो जाता है, तो नाममात्र GDP बढ़कर ₹55,000 हो जाएगा—अर्थात 10% की बढ़त। फिर भी किसी के पास कोई अतिरिक्त शर्ट नहीं आई।

वास्तविक GDP मूल्य को ₹500 के आधार-वर्ष के स्तर पर ही स्थिर रखता है। वास्तविक GDP के अनुसार उत्पादन अभी भी ₹50,000 ही है, जो 0% की मात्रा वृद्धि दर्शाता है। नाममात्र और वास्तविक वृद्धि के बीच का यह अंतर GDP डिफ्लेटर कहलाता है, जो पूरी अर्थव्यवस्था में फैली महँगाई को दर्शाता है।

| माप | वर्ष 1 का उत्पादन और मूल्य | वर्ष 2 का उत्पादन और मूल्य | घोषित वृद्धि |
| --- | --- | --- | --- |
| नाममात्र GDP | 100 कमीज़ें × ₹500 = ₹50,000 | 100 कमीज़ें × ₹550 = ₹55,000 | +10% |
| वास्तविक GDP | 100 कमीज़ें × ₹500 = ₹50,000 | 100 कमीज़ें × ₹500 = ₹50,000 | 0% |

जब आप व्यापारिक समाचारों में आर्थिक वृद्धि का कोई सामान्य शीर्षक देखते हैं, तो वह लगभग सदा वर्ष-दर-वर्ष वास्तविक GDP वृद्धि को ही दर्शाता है।

---

## GVA: आपूर्ति के नज़रिए से अर्थव्यवस्था को देखना

**सकल मूल्य वर्धन (GVA) अप्रत्यक्ष कर और सब्सिडी जोड़ने या घटाने से पहले विभिन्न क्षेत्रों—कृषि, उद्योग और सेवा क्षेत्र—द्वारा सृजित मूल्य को मापता है।** यदि GDP यह पूछता है कि अंतिम वस्तुएँ किसने खरीदीं, तो GVA यह देखता है कि उनका उत्पादन किसने किया। प्रत्येक क्षेत्र का मूल्य वर्धन केवल उसका कुल उत्पादन घटाकर उसमें उपयोग की गई मध्यवर्ती सामग्री की लागत होती है।

यह गणितीय संबंध इन्हें सीधे जोड़ता है:

**GDP = GVA + उत्पादों पर कर − उत्पादों पर सब्सिडी**

शुद्ध अप्रत्यक्ष कर (कर घटाकर सब्सिडी) उत्पादन और व्यय के बीच एक सेतु का काम करते हैं। यदि सरकार किसी तिमाही में सब्सिडी में भारी कटौती करती है या अधिक अप्रत्यक्ष कर जुटाती है, तो कारखानों और खेतों का उत्पादन स्थिर रहने पर भी GDP की वृद्धि GVA की वृद्धि से अधिक दिख सकती है। दोनों आँकड़ों को एक साथ देखने से करों के फेरबदल के कारण वास्तविक गतिविधियों की गलत समझ नहीं बनती।

---

## यह आँकड़ा कैसे तैयार होता है

**भारत में, सांख्यिकी और कार्यक्रम कार्यान्वयन मंत्रालय (MoSPI) के अंतर्गत राष्ट्रीय सांख्यिकी कार्यालय (NSO) राष्ट्रीय खातों के आँकड़े जारी करता है।** आधिकारिक GDP आँकड़े त्रैमासिक आधार पर जारी किए जाते हैं, जो तिमाही समाप्त होने के लगभग दो महीने बाद आते हैं।

शुरुआती त्रैमासिक अनुमान उच्च-आवृत्ति संकेतकों, संगठित क्षेत्र की कंपनियों की रिपोर्टों और कर संग्रह पर निर्भर करते हैं। क्योंकि व्यापक डेटा आने में समय लगता है—विशेषकर असंगठित क्षेत्र से—इसलिए इन आँकड़ों में कई बार संशोधन किए जाते हैं। कोई भी आँकड़ा अंतिम ऐतिहासिक रिकॉर्ड बनने से पहले कई वर्षों में अग्रिम अनुमान, अनंतिम अनुमान और पहले, दूसरे तथा तीसरे संशोधित अनुमान से होकर गुज़रता है।

---

## त्रैमासिक बनाम वार्षिक आँकड़ों को समझना

**अधिकांश भारतीय त्रैमासिक रिपोर्टें किसी तिमाही की तुलना पिछले वर्ष की उसी तिमाही (YoY) से करती हैं, जिससे मौसमी उतार-चढ़ाव का भ्रम नहीं होता।** भारत की आर्थिक गतिविधियाँ त्योहारों और फसलों की कटाई वाली तिमाहियों में उछाल से बढ़ती हैं और मानसून के महीनों में धीमी पड़ जाती हैं। सीधे एक तिमाही की तुलना पिछली तिमाही (QoQ) से करने पर नियमित मौसमी बदलावों को अचानक आई उछाल या मंदी समझने की भूल हो सकती है।

---

## GDP की सुर्खियाँ क्या छिपा जाती हैं

- **असंगठित क्षेत्र से जुड़ी कमियाँ।** शुरुआती अनुमान काफी हद तक संगठित और औपचारिक कंपनियों के आँकड़ों पर निर्भर होते हैं। जब नीतियों या ऋण उपलब्धता का प्रभाव संगठित और असंगठित इकाइयों पर अलग-अलग पड़ता है, तो आरंभिक अनुमान असंगठित अर्थव्यवस्था की स्थिति को पूरी तरह उचित नहीं दिखा पाते।
- **आधार प्रभाव (बेस इफेक्ट)।** आर्थिक मंदी या पिछले दुर्बल वर्ष के बाद दिखने वाली ऊँची वृद्धि दर किसी अप्रत्याशित उछाल का प्रमाण नहीं होती; यह केवल पिछले वर्ष के निचले शुरुआती स्तर का परिणाम होती है।
- **असमानता और बँटवारा।** GDP पूरे देश के कुल उत्पादन की मात्रा को मापता है, यह नहीं कि वह लाभ परिवारों के बीच कैसे बँटा है। देश का औसत स्तर बढ़ना संभव है जबकि आम लोगों की मध्यिका आय वहीं की वहीं ठहरी रहे।
- **कल्याण और बाहरी प्रभाव।** GDP आपदाओं के बाद होने वाले राहत कार्यों और चिकित्सा व्यय को भी उत्पादन में सकारात्मक योग मान लेता है, जबकि यह प्राकृतिक संसाधनों के ह्रास और घर में बिना वेतन के किए गए काम को पूरी तरह अनदेखा कर देता है।

---

## चाय की दुकान पर वापसी

देव फिर से अपने फ़ोन की ओर देखता है। "तो यदि कीमतें 4% बढ़ीं और नाममात्र GDP 10% बढ़ा, तो वास्तविक उत्पादन में वृद्धि लगभग 6% ही हुई है।" मीरा सहमति में सिर हिलाती है। "वही तो। 10% केवल रुपयों का कुल लेन-देन दिखाता है, किंतु 6% वास्तव में उत्पादित अतिरिक्त सामान को दर्शाता है।"

---

## याद रखने योग्य एक प्रश्न

*जब कोई शीर्षक आर्थिक वृद्धि की बात करता है, तो क्या वह वास्तविक उत्पादन के विस्तार की जानकारी दे रहा है या केवल महँगाई के कारण बढ़े हुए भावों की?*

**सीधी बात:** GDP के आँकड़े बाज़ार में होने वाले कुल लेन-देन को मापते हैं, किंतु वे यह नहीं बता सकते कि वह धन समाज में कितनी बराबरी से बँटा है या सामान्य परिवारों का जीवन स्तर सचमुच सुधरा भी है या नहीं।

**टर्मिनल पर देखें:** [आर्थिक वृद्धि](/economy/)

---

## अपनी समझ परखें

**1. यदि कोई अर्थव्यवस्था इस वर्ष भी पिछले वर्ष जितनी ही वस्तुओं और सेवाओं का उत्पादन करती है, किंतु सामान्य कीमतें 8% बढ़ जाती हैं, तो GDP पर क्या प्रभाव पड़ेगा?**

- **A.** नाममात्र GDP 8% बढ़ेगा, जबकि वास्तविक GDP की वृद्धि 0% रहेगी।
- **B.** वास्तविक और नाममात्र GDP दोनों 8% बढ़ेंगे।
- **C.** वास्तविक GDP 8% बढ़ेगा, जबकि नाममात्र GDP की वृद्धि 0% रहेगी।
- **D.** वास्तविक और नाममात्र GDP दोनों पूरी तरह अपरिवर्तित रहेंगे।

<details><summary>उत्तर देखें</summary>

**A. नाममात्र GDP 8% बढ़ेगा, जबकि वास्तविक GDP की वृद्धि 0% रहेगी।** — नाममात्र GDP प्रचलित बाज़ार भाव पर उत्पादन को मापता है, इसलिए बढ़ी हुई कीमतें इसे 8% बढ़ा देती हैं। वास्तविक GDP उत्पादन की मात्रा को मापने के लिए मूल्यों को एक स्थिर आधार पर रखता है, इसलिए इसकी वृद्धि 0% ही रहती है।

</details>

**2. सकल मूल्य वर्धन (GVA) को सकल घरेलू उत्पाद (GDP) से कौन सा घटक जोड़ता है?**

- **A.** कंपनियों का लाभांश वितरण कर और रोकी गई कमाई।
- **B.** उत्पादों पर शुद्ध कर (कर घटाकर सब्सिडी)।
- **C.** भौतिक पूँजीगत संपत्तियों का मूल्यह्रास।
- **D.** विदेशी मुद्रा भंडार।

<details><summary>उत्तर देखें</summary>

**B. उत्पादों पर शुद्ध कर (कर घटाकर सब्सिडी)।** — GDP बराबर होता है GVA प्लस उत्पादों पर कर माइनस उत्पादों पर सब्सिडी। उत्पादों पर शुद्ध कर ही इन दोनों मापों के बीच का सटीक लेखा सेतु है।

</details>

**3. भारत की त्रैमासिक GDP रिपोर्टें पिछली तिमाही (QoQ) की तुलना में वर्ष-दर-वर्ष (YoY) तुलना पर अधिक ध्यान क्यों देती हैं?**

- **A.** वर्ष-दर-वर्ष तुलना सांख्यिकी संस्थाओं द्वारा किए जाने वाले सभी संशोधनों को समाप्त कर देती है।
- **B.** अंतरराष्ट्रीय लेखा नियमों के अंतर्गत तिमाही-दर-तिमाही तुलना प्रतिबंधित है।
- **C.** वर्ष-दर-वर्ष तुलना मानसून या त्योहारी तिमाहियों जैसे सामान्य मौसमी बदलावों को आर्थिक चक्र के बदलाव समझने से बचाती है।
- **D.** तिमाही-दर-तिमाही डेटा को महँगाई के अनुसार समायोजित नहीं किया जा सकता।

<details><summary>उत्तर देखें</summary>

**C. वर्ष-दर-वर्ष तुलना मानसून या त्योहारी तिमाहियों जैसे सामान्य मौसमी बदलावों को आर्थिक चक्र के बदलाव समझने से बचाती है।** — भारत में आर्थिक गतिविधियों पर कृषि और त्योहारों के चक्रों का गहरा मौसमी प्रभाव पड़ता है। अलग-अलग वर्षों की एक ही कैलेंडर तिमाही की तुलना करने से यह नियमित मौसमी प्रभाव निष्प्रभावी हो जाता है।

</details>

---

*यह मार्गदर्शिका केवल सामान्य शैक्षिक उद्देश्य के लिए है। यह बाज़ार और आर्थिक आँकड़ों की कार्यप्रणाली समझाती है और व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।*

### आगे पढ़ें

- **शब्दावली:** [सकल घरेलू उत्पाद (GDP)](/hi/glossary/#gross-domestic-product) · [नाममात्र GDP](/hi/glossary/#nominal-gdp) · [वास्तविक GDP](/hi/glossary/#real-gdp) · [सकल मूल्य वर्धन (GVA)](/hi/glossary/#gross-value-added) · [GDP डिफ्लेटर](/hi/glossary/#gdp-deflator) · [आधार प्रभाव (बेस इफेक्ट)](/hi/glossary/#base-effect)
