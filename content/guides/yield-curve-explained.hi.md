---
title: "यील्ड कर्व: आकार, ढलान और 10-वर्ष बनाम 1-वर्ष का अंतर"
slug: "yield-curve-explained"
description: "तीव्र, समतल और उल्टे यील्ड कर्व क्या दर्शाते हैं, 10-वर्ष बनाम 1-वर्ष का अंतर कैसे बनता है, और ऋणपत्र की ढलान केवल आज की स्थिति मापने वाला थर्मामीटर क्यों है, भविष्य बताने वाला कोई साधन नहीं।"
canonical: "https://markets.fundyourfreedom.in/hi/guides/yield-curve-explained/"
lang: "hi"
domain: "data"
track: "Interest Rates and Bonds"
level: "applied"
prerequisites: []
also_covers: ["10-वर्ष बनाम 1-वर्ष जी-सेक फैलाव", "तीव्र, समतल और उल्टे यील्ड कर्व", "ब्याज दरों की अवधि संरचना"]
terminal_section: "यील्ड कर्व"
terminal_anchor: "/economy/"
last_reviewed: "2026-12-11"
---

# यील्ड कर्व: आकार, ढलान और 10-वर्ष बनाम 1-वर्ष का अंतर

*इस मार्गदर्शिका के अंत तक, आप समझ जाएँगे कि यील्ड कर्व क्या दर्शाता है, लंबी और छोटी अवधि के ऋणपत्रों के बीच का अंतर कैसे मापा जाता है, और इसकी ढलान भविष्य का वचन करने के बजाय केवल आज की स्थिति क्यों बताती है।*

रविवार की सुबह चाय पर, वरुण ऋणपत्र से जुड़े एक शीर्षक की ओर संकेत करता है। "10-वर्षीय जी-सेक का प्रतिफल 7.20% है, किंतु 1-वर्षीय पत्र 6.50% पर व्यापार कर रहा है (*केवल उदाहरण के लिए*)। दस वर्ष के लिए पूँजी बाँधने पर भी एक वर्ष की तुलना में बहुत कम अतिरिक्त लाभ मिल रहा है।" उसकी बहन मीरा सोच में पड़ जाती है। "क्या लंबी अवधि के लिए सदा बहुत अधिक प्रतिफल नहीं मिलना चाहिए?"

सदा ऐसा नहीं होता। जब लंबी और छोटी अवधि के ऋणपत्रों का अंतर बदलता है, तो बाज़ार वास्तव में तरलता और भविष्य के अनुमानों में आ रहे बदलाव का मूल्य निश्चित कर रहा होता है।

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="Yield Curve Postures Across Maturities">
  <title>Yield Curve Postures Across Maturities</title>
  <desc>यील्ड कर्व के तीन पारम्परिक रूप: सामान्य (ऊपर की ओर), समतल, और उल्टा।</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="yield-curve-explained-hi__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="yield-curve-explained-hi__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#0F766E" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#0F766E" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="yield-curve-explained-hi__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="yield-curve-explained-hi__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="yield-curve-explained-hi__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="yield-curve-explained-hi__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#yield-curve-explained-hi__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#yield-curve-explained-hi__blurShadow)"/>
  </g>

  <g id="yield-curve-explained-hi__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="168" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">Yield Curve Postures Across Maturities</text>
    <text x="960" y="218" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <line x1="300.0" y1="760.0" x2="1640.0" y2="760.0" stroke="#D6CBB8" stroke-width="1.8" stroke-dasharray="6 6"/><text x="280.0" y="768.0" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#64748B">6</text><line x1="300.0" y1="642.5" x2="1640.0" y2="642.5" stroke="#D6CBB8" stroke-width="1.8" stroke-dasharray="6 6"/><text x="280.0" y="650.5" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#64748B">6</text><line x1="300.0" y1="525.0" x2="1640.0" y2="525.0" stroke="#D6CBB8" stroke-width="1.8" stroke-dasharray="6 6"/><text x="280.0" y="533.0" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#64748B">7</text><line x1="300.0" y1="407.5" x2="1640.0" y2="407.5" stroke="#D6CBB8" stroke-width="1.8" stroke-dasharray="6 6"/><text x="280.0" y="415.5" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#64748B">7</text><line x1="300.0" y1="290.0" x2="1640.0" y2="290.0" stroke="#D6CBB8" stroke-width="1.8" stroke-dasharray="6 6"/><text x="280.0" y="298.0" text-anchor="end" font-family="Inter, sans-serif" font-size="22" font-weight="700" fill="#64748B">8</text><line x1="300.0" y1="760.0" x2="1640.0" y2="760.0" stroke="#1E293B" stroke-width="3"/>
    <text x="300.0" y="806.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="700" fill="#1E293B">1Y</text><text x="746.7" y="806.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="700" fill="#1E293B">3Y</text><text x="1193.3" y="806.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="700" fill="#1E293B">5Y</text><text x="1640.0" y="806.0" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="700" fill="#1E293B">10Y</text><polyline points="300.0,714.5 746.7,588.2 1193.3,461.8 1640.0,335.5" fill="none" stroke="#0F766E" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" pathLength="1" class="svga-ma" style="animation-duration:2.0s;animation-delay:0.4s;"/><circle cx="300.0" cy="714.5" r="7" fill="#0F766E" class="svga-late" style="animation-delay:1.4s;"/><circle cx="746.7" cy="588.2" r="7" fill="#0F766E" class="svga-late" style="animation-delay:1.4s;"/><circle cx="1193.3" cy="461.8" r="7" fill="#0F766E" class="svga-late" style="animation-delay:1.4s;"/><circle cx="1640.0" cy="335.5" r="7" fill="#0F766E" class="svga-late" style="animation-delay:1.4s;"/><polyline points="300.0,461.8 746.7,461.8 1193.3,461.8 1640.0,461.8" fill="none" stroke="#C2410C" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" pathLength="1" class="svga-ma" style="animation-duration:2.0s;animation-delay:0.8s;"/><circle cx="300.0" cy="461.8" r="7" fill="#C2410C" class="svga-late" style="animation-delay:1.7s;"/><circle cx="746.7" cy="461.8" r="7" fill="#C2410C" class="svga-late" style="animation-delay:1.7s;"/><circle cx="1193.3" cy="461.8" r="7" fill="#C2410C" class="svga-late" style="animation-delay:1.7s;"/><circle cx="1640.0" cy="461.8" r="7" fill="#C2410C" class="svga-late" style="animation-delay:1.7s;"/><polyline points="300.0,430.2 746.7,461.8 1193.3,493.4 1640.0,525.0" fill="none" stroke="#3730A3" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" pathLength="1" class="svga-ma" style="animation-duration:2.0s;animation-delay:1.2s;"/><circle cx="300.0" cy="430.2" r="7" fill="#3730A3" class="svga-late" style="animation-delay:2.0s;"/><circle cx="746.7" cy="461.8" r="7" fill="#3730A3" class="svga-late" style="animation-delay:2.0s;"/><circle cx="1193.3" cy="493.4" r="7" fill="#3730A3" class="svga-late" style="animation-delay:2.0s;"/><circle cx="1640.0" cy="525.0" r="7" fill="#3730A3" class="svga-late" style="animation-delay:2.0s;"/><rect x="420" y="876" width="28" height="10" rx="5" fill="#0F766E"/><text x="460" y="889" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="800" fill="#1E293B">Normal</text><rect x="860" y="876" width="28" height="10" rx="5" fill="#C2410C"/><text x="900" y="889" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="800" fill="#1E293B">Flat</text><rect x="1300" y="876" width="28" height="10" rx="5" fill="#3730A3"/><text x="1340" y="889" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="800" fill="#1E293B">Inverted</text>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">यील्ड कर्व के तीन पारम्परिक रूप: सामान्य (ऊपर की ओर), समतल, और उल्टा।</figcaption>
</figure>

## कड़ियों को जोड़ना: यह वक्र क्या दर्शाता है

**यील्ड कर्व एक ऐसी रेखा है जो एक ही दिन अलग-अलग परिपक्वता अवधि वाले सरकारी ऋणपत्रों द्वारा दिए जाने वाले वार्षिक ब्याज दरों को जोड़ती है।** जब भारत सरकार ऋण लेती है, तो वह 91 दिनों से लेकर 40 वर्षों तक के ऋणपत्र जारी करती है। क्योंकि इन सभी सरकारी ऋणपत्रों का देनदार एक ही होता है, इसलिए यह वक्र एक पूरी तरह विशुद्ध चर को अलग करके दिखाता है: समय का मूल्य।

सामान्य परिस्थितियों में, अपने धन को दस वर्षों के लिए बाँधना बारह महीनों के लिए रखने की तुलना में अधिक अनिश्चितता लाता है। ऋणदाता महँगाई के जोखिम और ब्याज दरों के उतार-चढ़ाव के बदले अतिरिक्त प्रतिफल की माँग करते हैं। क्योंकि लंबी अवधि के ऋण आमतौर पर अधिक प्रतिफल देते हैं, इसलिए एक सामान्य यील्ड कर्व ऊपर की ओर बढ़ता हुआ ढलान दिखाता है।

---

## तीन पारम्परिक आकार

**बाज़ार की स्थितियाँ इस वक्र को तीन अलग-अलग आकारों में ढालती हैं।**

- **सामान्य (ऊपर की ओर ढलान):** लंबी अवधि की दरें छोटी अवधि की दरों से सहज रूप से ऊपर रहती हैं। एक स्वस्थ अंतर यह दर्शाता है कि ऋणदाता स्थिर वृद्धि की आशा करते हैं और पूँजी को बाँधने के बदले उचित भरपाई चाहते हैं।
- **समतल:** छोटी अवधि और लंबी अवधि की दरें लगभग एक समान स्तर पर आ जाती हैं। 1-वर्षीय पत्र की तुलना में 10-वर्षीय पत्र रखने का अतिरिक्त लाभ घटकर शून्य के निकट पहुँच जाता है।
- **उल्टा (इनवर्टेड):** छोटी अवधि की दरें लंबी अवधि की दरों से ऊपर निकल जाती हैं। ऐसा तब होता है जब निकट अवधि में नकदी की उपलब्धता अत्यधिक कठिन हो जाती है, या जब बाज़ार के प्रतिभागी भविष्य में दरों में कटौती की आशा से लंबी अवधि के ऋणपत्रों को आक्रामक रूप से खरीदते हैं, जिससे लंबी अवधि का प्रतिफल गिर जाता है।

| वक्र की स्थिति | 1-वर्ष का प्रतिफल | 10-वर्ष का प्रतिफल | 10 वर्ष − 1 वर्ष का अंतर |
| --- | --- | --- | --- |
| तीव्र | 6.20% | 7.40% | +1.20% (120 bps) |
| मध्यम | 6.50% | 7.20% | +0.70% (70 bps) |
| समतल | 7.00% | 7.00% | 0.00% (0 bps) |
| उल्टा | 7.10% | 6.80% | −0.30% (−30 bps) |

*सारणी के सभी आँकड़े केवल समझाने के उद्देश्य से काल्पनिक रूप से रखे गए हैं।*

---

## 10-वर्ष बनाम 1-वर्ष का अंतर

**विश्लेषक इस ढलान पर दृष्टि रखने के लिए 10-वर्षीय प्रतिफल में से 1-वर्षीय प्रतिफल को घटाते हैं।** इस अंतर को अवधि फैलाव (टर्म स्प्रेड) कहा जाता है। यदि 10-वर्षीय ऋणपत्र 7.20% पर व्यापार करता है और 1-वर्षीय ट्रेजरी बिल 6.50% का प्रतिफल देता है, तो यह अंतर ठीक +0.70 प्रतिशत अंक या 70 आधार अंक (bps) होता है।

जब यह अंतर बढ़ता है, तो विश्लेषक कहते हैं कि वक्र *तीव्र (स्टीप)* हो रहा है। जब यह सिकुड़ता है, तो वक्र *समतल (फ्लैट)* हो रहा होता है। यदि यह शून्य से नीचे गिर जाता है, तो यह *उल्टा (इनवर्टेड)* हो जाता है। यह अंतर पूरे आकार को एक संकेतक में समेट देता है, जिससे पता चलता है कि लंबी अवधि के लिए ऋण देना छोटी अवधि में धन रखने की तुलना में कितना अधिक लाभ दे रहा है।

---

## यह आँकड़ा कैसे तैयार होता है

**भारत में, सरकारी यील्ड कर्व का संकलन प्रतिदिन फाइनेंशियल बेंचमार्क इंडिया प्राइवेट लिमिटेड (FBIL) द्वारा क्लियरिंग कॉर्पोरेशन ऑफ इंडिया (CCIL) के व्यापारिक आँकड़ों का उपयोग करके किया जाता है।** भारत सरकार की प्रतिभूतियों (जी-सेक) और ट्रेजरी बिलों में द्वितीयक बाज़ार के लेन-देन को प्रत्येक व्यवसायी सत्र के अंत में एकत्रित किया जाता है। FBIL सौदों के मूल्यों और प्रतिफलों के आधार पर एक सुगम गणितीय वक्र तैयार करता है, और प्रत्येक शाम इस मानक वक्र को प्रकाशित करता है। व्यापक आर्थिक सर्वेक्षणों के विपरीत, ये प्रतिफल बाज़ार में वास्तविक पूँजी की प्रतिबद्धता से निश्चित हुए भाव होते हैं, कोई संशोधित सांख्यिकीय अनुमान नहीं।

---

## यह ढलान आपको क्या नहीं बता सकती

- **यह एक थर्मामीटर है, कोई भविष्यवाणी नहीं।** एक उल्टा या समतल वक्र केवल यह दर्शाता है कि व्यापारी आज अपने सौदों को सुरक्षित रखने या दांव लगाने के लिए क्या मूल्य चुका रहे हैं। यह किसी आर्थिक मंदी या केंद्रीय बैंक द्वारा तत्काल ब्याज दर कटौती की गारंटी नहीं देता।
- **छोटी अवधि पर नीतिगत हस्तक्षेप का प्रभाव।** 1-वर्षीय दर मुख्य रूप से भारतीय रिज़र्व बैंक की नीतिगत रेपो दर और निकट अवधि के नकदी प्रबंधन से संचालित होती है। छोटी अवधि के प्रतिफल में उछाल प्रायः लंबी अवधि की निराशा के बजाय नकदी की तुरंत वाली तंगी को दर्शाता है।
- **वैश्विक पूँजी प्रवाह।** विदेशी निवेशकों की खरीदारी या घरेलू संस्थानों के लिए वैधानिक तरलता आवश्यकताएँ स्थानीय आर्थिक विचारों से अलग हटकर भी 10-वर्षीय प्रतिफल को दबा सकती हैं, जिससे ढलान का रूप बदल जाता है।
- **असमान बदलाव।** पूरा वक्र अंतर बदले बिना एक साथ ऊपर या नीचे खिसक सकता है। 4% प्रतिफल पर 70 bps का अंतर, 8% प्रतिफल पर 70 bps के अंतर से व्यवहार में पूरी तरह भिन्न होता है।

---

## बालकनी से वापसी

वरुण अपनी स्क्रीन पर 70 आधार अंकों के अंतर को पुनः देखता है। "तो 0.70 प्रतिशत अंक का यह अंतर कोई बिगड़ा हुआ बाज़ार नहीं है। यह केवल छोटी अवधि में नकदी की स्थिति और लंबी अवधि की माँग के बीच के वर्तमान संतुलन को दिखा रहा है।" मीरा मुस्कुराती है। "यह हमें बताता है कि आज समय का क्या मूल्य है, न कि यह कि अगले वर्ष रिज़र्व बैंक क्या करेगा।"

---

## याद रखने योग्य एक प्रश्न

*जब कोई समतल या तीव्र यील्ड कर्व का उल्लेख करता है, तो क्या वह आज की पूँजी लागत को समझ रहा है या यह मान बैठा है कि इससे भविष्य देखा जा सकता है?*

**सीधी बात:** यील्ड कर्व आज के समय में विभिन्न परिपक्वता अवधियों में पूँजी के मूल्य को स्पष्ट रूप से मापता है। यह केवल यह दर्शाता है कि खरीदार और विक्रेता आज किस स्तर पर सहमत हुए हैं, न कि यह कि कल अर्थव्यवस्था का ऋतु कैसा रहेगा।

**टर्मिनल पर देखें:** [यील्ड कर्व](/economy/)

---

## अपनी समझ परखें

**1. यील्ड कर्व क्या प्रदर्शित करता है?**

- **A.** एक दशक के दौरान किसी एकल 10-वर्षीय सरकारी ऋणपत्र का ऐतिहासिक मूल्य चार्ट
- **B.** विभिन्न शेयर क्षेत्रों द्वारा दिए जाने वाले लाभांश की तुलना
- **C.** किसी एक निश्चित समय पर एक ही देनदार के विभिन्न परिपक्वता वाले ऋणपत्रों का वार्षिक प्रतिफल
- **D.** बैंक जमा ब्याज दरों और राष्ट्रीय मुद्रास्फीति के बीच का अंतर

<details><summary>उत्तर देखें</summary>

**C. किसी एक निश्चित समय पर एक ही देनदार के विभिन्न परिपक्वता वाले ऋणपत्रों का वार्षिक प्रतिफल** — एक यील्ड कर्व किसी विशिष्ट दिन एक ही जारीकर्ता (आमतौर पर संप्रभु सरकार) के विभिन्न परिपक्वता अवधियों वाले ऋणपत्रों के प्रतिफल को रेखांकित करता है।

</details>

**2. यदि 10-वर्षीय जी-सेक का प्रतिफल 7.20% है और 1-वर्षीय पत्र का प्रतिफल 6.50% है, तो 10Y − 1Y का अंतर क्या होगा?**

- **A.** +0.70 प्रतिशत अंक (70 bps)
- **B.** +1.20 प्रतिशत अंक (120 bps)
- **C.** −0.70 प्रतिशत अंक (−70 bps)
- **D.** +13.70 प्रतिशत अंक

<details><summary>उत्तर देखें</summary>

**A. +0.70 प्रतिशत अंक (70 bps)** — 7.20% में से 6.50% घटाने पर ठीक +0.70 प्रतिशत अंक या 70 आधार अंक प्राप्त होते हैं।

</details>

**3. भारत में कौन सी संस्था व्यापारिक आँकड़ों से आधिकारिक दैनिक मानक संप्रभु यील्ड कर्व का संकलन और प्रकाशन करती है?**

- **A.** एसोसिएशन ऑफ म्यूचुअल फंड्स इन इंडिया (AMFI)
- **B.** फाइनेंशियल बेंचमार्क इंडिया प्राइवेट लिमिटेड (FBIL)
- **C.** इंसॉल्वेंसी एंड बैंकरप्सी बोर्ड ऑफ इंडिया (IBBI)
- **D.** सांख्यिकी और कार्यक्रम कार्यान्वयन मंत्रालय (MoSPI)

<details><summary>उत्तर देखें</summary>

**B. फाइनेंशियल बेंचमार्क इंडिया प्राइवेट लिमिटेड (FBIL)** — FBIL प्रत्येक शाम CCIL से प्राप्त द्वितीयक बाज़ार लेन-देन आँकड़ों का उपयोग करके मानक यील्ड कर्व की गणना और प्रकाशन करता है।

</details>

---

*यह मार्गदर्शिका केवल सामान्य शैक्षिक उद्देश्य के लिए है। यह बाज़ार और आर्थिक आँकड़ों की कार्यप्रणाली समझाती है और व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।*

### आगे पढ़ें

- **शब्दावली:** [यील्ड कर्व](/hi/glossary/#yield-curve) · [जी-सेक](/hi/glossary/#g-sec) · [आधार अंक (बेसिस पॉइंट्स)](/hi/glossary/#basis-points) · [अवधि फैलाव (टर्म स्प्रेड)](/hi/glossary/#term-spread) · [उल्टा यील्ड कर्व (इनवर्टेड यील्ड कर्व)](/hi/glossary/#inverted-yield-curve) · [ट्रेजरी बिल](/hi/glossary/#treasury-bill)
