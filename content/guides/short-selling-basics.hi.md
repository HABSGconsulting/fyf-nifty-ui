---
title: "शॉर्ट सेलिंग और शॉर्ट स्थिति बनाना"
slug: "short-selling-basics"
description: "खरीदने से पहले बेचने की प्रक्रिया कैसे काम करती है, शेयर उधार लेने या डेरिवेटिव्स के उपयोग का तंत्र, और शॉर्ट सेलिंग में असंतुलित जोखिम क्यों होता है।"
canonical: "https://markets.fundyourfreedom.in/hi/guides/short-selling-basics/"
lang: "hi"
domain: "concepts"
track: "Derivatives Basics"
level: "foundation"
prerequisites: []
also_covers: ["गिरते भाव से लाभ कमाना", "इक्विटी और फ्यूचर्स में शॉर्ट करना", "शॉर्ट स्क्वीज़ का जोखिम"]
terminal_section: "मार्गदर्शिकाएँ"
terminal_anchor: "/guides/"
last_reviewed: "2026-12-10"
---

# शॉर्ट सेलिंग और शॉर्ट स्थिति बनाना

*इस गाइड के अंत तक, आप समझ जाएँगे कि किसी शेयर का भाव गिरने पर कोई ट्रेडर लाभ कैसे कमाता है, व्यवहार में शॉर्ट स्थितियाँ कैसे काम करती हैं, और इसमें हानि की संभावना सामान्य निवेश से अलग क्यों होती है।*

शाम की चाय पर एक टेक पार्क के कैफेटेरिया में देव अपने फोन की स्क्रीन देख रहा है। "इस कंपनी के शेयर आज 10% गिर गए," वह लंबी सांस लेकर कहता है, "सबको हानि हुई होगी।"
मीरा अपनी चाय का घूंट लेती है। "सबको नहीं। कुछ लोगों ने इसके गिरने पर ही मुनाफा कमाया है।"
देव चौंककर देखता है। "जो चीज़ कभी खरीदी ही नहीं, उसे कोई बेच कैसे सकता है?"

अधिकांश निवेश का अर्थ कम भाव पर खरीदना और ऊँचे भाव पर बेचना होता है। शॉर्ट स्थिति इस क्रम को पूरी तरह उलट देती है—भाव में गिरावट का लाभ उठाने के लिए पहले बेचा जाता है और बाद में खरीदा जाता है।

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="शॉर्ट सेलिंग की कार्यप्रणाली">
  <title>शॉर्ट सेलिंग की कार्यप्रणाली</title>
  <desc>शेयर उधार लेने से लेकर वापस लौटाने तक नकद शॉर्ट स्थिति का चक्र।</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="short-selling-basics-hi__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="short-selling-basics-hi__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#3730A3" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#3730A3" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="short-selling-basics-hi__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="short-selling-basics-hi__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="short-selling-basics-hi__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="short-selling-basics-hi__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#short-selling-basics-hi__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#short-selling-basics-hi__blurShadow)"/>
  </g>

  <g id="short-selling-basics-hi__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="172" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">शॉर्ट सेलिंग की कार्यप्रणाली</text>
    <text x="960" y="226" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.40s;"><rect x="200" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><circle cx="375" cy="362" r="32" fill="#0F766E"/><text x="375" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">1</text><text x="375" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">1</text><text x="375" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">एक्सचेंज के ऋण मंच के</text><text x="375" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">माध्यम से ऋणदाता से शेयर</text><text x="375" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">उधार लें।</text></g><line x1="556" y1="580" x2="584" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.60s;"/><polygon points="584,580 572,571 572,589" fill="#64748B" class="svga-late" style="animation-delay:0.60s;"/><g class="svga-btn" style="animation-delay:0.75s;"><rect x="590" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#3730A3" stroke-width="3"/><circle cx="765" cy="362" r="32" fill="#3730A3"/><text x="765" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">2</text><text x="765" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">2</text><text x="765" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">उधार लिए गए शेयरों को</text><text x="765" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">खुले बाज़ार में वर्तमान</text><text x="765" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">भाव पर बेचें।</text></g><line x1="946" y1="580" x2="974" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.95s;"/><polygon points="974,580 962,571 962,589" fill="#64748B" class="svga-late" style="animation-delay:0.95s;"/><g class="svga-btn" style="animation-delay:1.10s;"><rect x="980" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><circle cx="1155" cy="362" r="32" fill="#C2410C"/><text x="1155" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">3</text><text x="1155" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">3</text><text x="1155" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">बाज़ार से नए भाव पर</text><text x="1155" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">शेयरों को वापस खरीदें।</text></g><line x1="1336" y1="580" x2="1364" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:1.30s;"/><polygon points="1364,580 1352,571 1352,589" fill="#64748B" class="svga-late" style="animation-delay:1.30s;"/><g class="svga-btn" style="animation-delay:1.45s;"><rect x="1370" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#DC2626" stroke-width="3"/><circle cx="1545" cy="362" r="32" fill="#DC2626"/><text x="1545" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">4</text><text x="1545" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">4</text><text x="1545" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">उधार शुल्क के साथ शेयर</text><text x="1545" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">ऋणदाता को वापस सौंपें।</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">शेयर उधार लेने से लेकर वापस लौटाने तक नकद शॉर्ट स्थिति का चक्र।</figcaption>
</figure>

## पहले बेचना, बाद में खरीदना

**शॉर्ट सेलिंग एक ऐसा समझौता है जिसमें आज कोई संपत्ति बेची जाती है और बाद में भिन्न भाव पर उसे वापस खरीदा जाता है।** सामान्य जीवन में लोग कोई संपत्ति खरीदते हैं, उसका मूल्य बढ़ने की प्रतीक्षा करते हैं, और मूल्य के अंतर से लाभ कमाने के लिए उसे बेच देते हैं। शॉर्ट सेलिंग इस समय-क्रम को उलट देती है: आप आज के भाव पर पहले बेचते हैं और बाद में कम भाव पर उस संपत्ति को वापस खरीदने का प्रयास करते हैं।

इसका गणितीय लेखा-जोखा पूरी तरह वही है, केवल क्रम उल्टा है (*केवल उदाहरण के लिए*):
- यदि आप ₹1,000 पर एक शेयर बेचते हैं और बाद में उसे ₹800 पर वापस खरीदते हैं, तो ₹200 का अंतर आपका लाभ है।
- यदि इसके विपरीत शेयर का भाव ₹1,200 तक चढ़ जाता है, तो उसे वापस खरीदने में ₹1,200 का खर्च आएगा, जिससे ₹200 की हानि होगी।

नकद बाज़ार में आप बेचने के लिए मनमाने ढंग से शेयर उत्पन्न नहीं कर सकते। कोई निवेशक औपचारिक ऋण तंत्र के माध्यम से किसी ऋणदाता से शेयर उधार लेता है, उन उधार लिए गए शेयरों को खुले बाज़ार में बेचता है, और बाद में ऋणदाता को लौटाने के लिए शेयर बाज़ार से उन्हें वापस खरीदता है। ऋणदाता को अपने शेयर उधार देने के बदले एक शुल्क प्राप्त होता है।

---

## शॉर्ट स्थिति बनाने के तीन मार्ग

**ट्रेडर्स मंदी का विचार तीन मुख्य माध्यमों से व्यक्त करते हैं, जिनमें से प्रत्येक की समयावधि और दायित्व भिन्न होते हैं।**

- **इंट्राडे नकद शॉर्टिंग।** सामान्य शेयर व्यापार में, शेयर बाज़ार सुबह ऐसे शेयरों को बेचने की अनुमति देता है जो आपके पास नहीं हैं, बशर्ते उसी दोपहर बाज़ार बंद होने से पहले वह स्थिति वापस खरीद ली जाए। यदि कोई ट्रेडर बाज़ार बंद होने तक शेयर वापस खरीदने में विफल रहता है, तो दलाल या शेयर बाज़ार नीलामी के माध्यम से उस सौदे का बलपूर्वक निपटान करता है।
- **प्रतिभूति उधार और ऋण (SLB)।** नकद बाज़ार में कई दिनों या हफ्तों तक शॉर्ट स्थिति बनाए रखने के लिए, एक निवेशक आधिकारिक शेयर बाज़ार ऋण मंच के माध्यम से शेयर उधार लेता है, उधार का ब्याज चुकाता है, और स्थिति समाप्त करते समय शेयर लौटा देता है।
- **डेरिवेटिव अनुबंध।** वास्तव में शेयर उधार लेने के स्थान पर कई बाज़ार प्रतिभागी फ्यूचर्स अनुबंध बेचते हैं या पुट ऑप्शन खरीदते हैं। फ्यूचर्स अनुबंध बेचने से निश्चित भाव पर सूचकांक या शेयर देने की बाध्यता निश्चित हो जाती है, जिससे बाज़ार गिरने पर लाभ मिलता है।

---

## जोखिम का असंतुलन

**पारंपरिक खरीद वाली स्थिति में हानि सीमित और लाभ असीमित होता है, किंतु शॉर्ट स्थिति में जोखिम का स्वरूप ठीक इसके विपरीत होता है।**

जब आप ₹1,000 में कोई शेयर खरीदते हैं, तो सबसे प्रतिकूल परिणाम यह हो सकता है कि कंपनी दिवालिया हो जाए और शेयर का भाव ₹0 पर आ जाए। आपकी अधिकतम संभावित हानि ₹1,000 होगी, अर्थात आपकी पूँजी का 100% हिस्सा। वहीं दूसरी ओर, सैद्धांतिक रूप से भाव ₹2,000, ₹5,000 या उससे भी अधिक बढ़ सकता है।

जब आप ₹1,000 पर कोई शेयर शॉर्ट करते हैं, तो सबसे अनुकूल परिणाम यह होता है कि कंपनी ₹0 पर आ जाए। आपका अधिकतम संभावित लाभ केवल ₹1,000 तक सीमित रहता है। किंतु यदि शेयर का भाव ₹2,500 तक उछल जाता है, तो उसे वापस खरीदने पर ₹1,500 की हानि होगी—जो संपत्ति के आरंभिक मूल्य से भी अधिक है। क्योंकि शेयर के भाव की कोई ऊपरी सीमा नहीं होती, इसलिए शॉर्ट स्थिति में संभावित हानि की कोई सीमा नहीं होती।

| स्थिति | अधिकतम लाभ | अधिकतम हानि |
| --- | --- | --- |
| लॉन्ग (₹1,000 पर खरीद) | असीमित | ₹1,000 (100%) |
| शॉर्ट (₹1,000 पर बिक्री) | ₹1,000 | सैद्धांतिक रूप से असीमित |

*तालिका के आँकड़े केवल उदाहरण के लिए हैं।*

---

## जहाँ शॉर्ट सेलिंग में छिपी हुई बाधाएँ सामने आती हैं

- **शॉर्ट स्क्वीज़ का संकट।** यदि भारी मात्रा में शॉर्ट किया गया कोई शेयर बढ़ने लगता है, तो अपनी हानि सीमित करने के लिए शॉर्ट सेलर शेयर खरीदने के लिए दौड़ पड़ते हैं। घबराहट में की गई इस खरीद से भाव और ऊपर चढ़ जाता है, जिससे शेष शॉर्ट सेलर लगातार बढ़ती कीमतों के चक्रव्यूह में फँस जाते हैं।
- **उधार की लागत और समय पूर्व वापसी।** शेयर उधार लेना निःशुल्क नहीं होता; ऋणदाता ब्याज वसूलते हैं जो प्रतिदिन जुड़ता रहता है, जिससे संभावित लाभ घटता जाता है। इसके अतिरिक्त, ऋणदाता असुविधाजनक समय पर भी अपने शेयर वापस माँग सकता है।
- **लाभांश की देनदारी।** शॉर्ट सेलर शेयर का वास्तविक स्वामी नहीं होता; उसने इसे उधार लिया होता है। यदि स्थिति खुली रहने के दौरान कंपनी लाभांश घोषित करती है, तो शॉर्ट सेलर को वह लाभांश मूल ऋणदाता को चुकाना पड़ता है।
- **मार्जिन कॉल और सौदों का बलपूर्वक कटना।** खुली शॉर्ट स्थितियों को बनाए रखने के लिए दलाल जमानत राशि की माँग करते हैं। यदि बाज़ार स्थिति के विपरीत ऊपर चढ़ता है, तो दलाल तत्काल अतिरिक्त नकद की माँग करता है, और राशि न मिलने पर सौदे को बलपूर्वक बंद कर देता है।

---

## चाय की मेज पर वापसी

मीरा ने देव को दूसरा नैपकिन थमाया। "इसे ऐसे समझो कि तुमने अपने मित्र से एक पुस्तक उधार ली और आज दुकान पर बेच दी, इस आशा में कि अगले सप्ताह वही पुस्तक तुम्हें सस्ते में मिल जाएगी।"
देव ने धीरे से सिर हिलाया। "और यदि वह पुस्तक अगले सप्ताह बहुत दुर्लभ और महँगी हो गई, तो उसे लौटाने में मेरी कमाई से कहीं अधिक खर्च हो जाएगा।"
"उचित समझा," मीरा मुस्कुराई। "तुम्हारी देनदारी रुपयों में नहीं, उस वस्तु के रूप में है।"

---

## याद रखने योग्य एक प्रश्न

*यदि यह स्थिति मेरे अनुमान के विपरीत जाती है, तो मुझे अधिकतम कितनी हानि हो सकती है?*

**सीधी बात:** शॉर्ट सेलिंग बाज़ार में नकारात्मक समाचारों और उचित मूल्य निर्धारण को दर्शाने की सुविधा देती है, किंतु उधार की लागत, लाभांश के दायित्व, और असीमित हानि का जोखिम इसे सामान्य संपत्ति रखने की तुलना में अत्यधिक दुर्बल बना देते हैं।

---

## अपनी समझ परखें

**1. जब कोई ट्रेडर किसी शेयर में शॉर्ट स्थिति बनाता है तो क्या होता है?**

- **A.** वे पहले शेयर बेचते हैं ताकि बाद में कम भाव पर उन्हें वापस खरीद सकें
- **B.** वे भाव बढ़ने की प्रत्याशा में उधार ली गई पूँजी से शेयर खरीदते हैं
- **C.** वे कंपनी के लाभांश भुगतान को रोकने का एक आपसी अनुबंध करते हैं
- **D.** वे एक्सचेंज के माध्यम से इक्विटी शेयरों को ऋणपत्रों में बदल देते हैं

<details><summary>उत्तर देखें</summary>

**A. वे पहले शेयर बेचते हैं ताकि बाद में कम भाव पर उन्हें वापस खरीद सकें** — शॉर्ट सेलिंग सामान्य क्रम को उलट देती है: ट्रेडर आज उधार लिए गए या इंट्राडे शेयर बेचता है ताकि बाद में उन्हें कम भाव पर वापस खरीद सके।

</details>

**2. शॉर्ट स्थिति का जोखिम स्वरूप सामान्य खरीद वाली स्थिति से मूलभूत रूप से अलग क्यों होता है?**

- **A.** यदि शॉर्ट स्थिति को एक वर्ष से अधिक रखा जाए तो उसमें कोई हानि नहीं हो सकती
- **B.** खरीद वाली स्थिति में असीमित हानि की संभावना होती है क्योंकि शेयर का भाव शून्य से नीचे जा सकता है
- **C.** शॉर्ट स्थिति में संभावित लाभ सीमित होता है और संभावित हानि सैद्धांतिक रूप से असीमित होती है
- **D.** शॉर्ट स्थिति पर शेयर बाज़ार से निश्चित ब्याज की गारंटी मिलती है

<details><summary>उत्तर देखें</summary>

**C. शॉर्ट स्थिति में संभावित लाभ सीमित होता है और संभावित हानि सैद्धांतिक रूप से असीमित होती है** — क्योंकि किसी शेयर का भाव शून्य से नीचे नहीं गिर सकता, इसलिए शॉर्ट बिक्री पर अधिकतम लाभ आरंभिक भाव तक सीमित रहता है। किंतु भाव बढ़ने की कोई सीमा न होने के कारण संभावित हानि असीमित होती है।

</details>

**3. शेयर बाज़ार में 'शॉर्ट स्क्वीज़' किस कारण से उत्पन्न होता है?**

- **A.** ऋणदाताओं द्वारा सभी बकाया शेयर ऋणों को अचानक क्षमा कर देने से
- **B.** एक्सचेंज द्वारा सभी फ्यूचर्स अनुबंधों पर स्थायी व्यापार रोक लगाने से
- **C.** भावों में तीव्र गिरावट से जिसके कारण शॉर्ट सेलरों को अत्यधिक लाभ हो जाता है
- **D.** बढ़ते भावों के कारण शॉर्ट सेलरों द्वारा अपनी हानि रोकने के लिए एक साथ शेयर वापस खरीदने से

<details><summary>उत्तर देखें</summary>

**D. बढ़ते भावों के कारण शॉर्ट सेलरों द्वारा अपनी हानि रोकने के लिए एक साथ शेयर वापस खरीदने से** — जब भारी शॉर्ट स्थिति वाली किसी संपत्ति का भाव बढ़ने लगता है, तो शॉर्ट सेलर अपनी स्थिति काटने के लिए शेयर खरीदने लगते हैं, जिससे तीव्र उछाल आता है और अतिरिक्त खरीद का दबाव बढ़ता है।

</details>

**4. यदि कोई ट्रेडर ₹1,000 पर किसी शेयर को शॉर्ट करता है और कंपनी दिवालिया होकर ₹0 पर आ जाती है, तो ट्रेडर का प्रति शेयर कुल लाभ क्या होगा?**

- **A.** ₹0
- **B.** ₹1,000
- **C.** ₹2,000
- **D.** ₹500

<details><summary>उत्तर देखें</summary>

**B. ₹1,000** — ट्रेडर को आरंभिक बिक्री से ₹1,000 मिले और वह ₹0 पर शेयर वापस खरीदता है, जिससे उसे प्रति शेयर अधिकतम संभावित ₹1,000 का लाभ मिलता है।

</details>

---

*यह मार्गदर्शिका केवल सामान्य शैक्षिक उद्देश्य के लिए है। यह बाज़ार और आर्थिक आँकड़ों की कार्यप्रणाली समझाती है और व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।*

### आगे पढ़ें

- **शब्दावली:** [शॉर्ट सेलिंग](/hi/glossary/#short-selling) · [शॉर्ट स्क्वीज़](/hi/glossary/#short-squeeze) · [प्रतिभूति उधार और ऋण (SLB)](/hi/glossary/#securities-lending-and-borrowing) · [मार्जिन कॉल](/hi/glossary/#margin-call) · [शॉर्ट स्थिति काटना (कवरिंग)](/hi/glossary/#covering-a-short)
