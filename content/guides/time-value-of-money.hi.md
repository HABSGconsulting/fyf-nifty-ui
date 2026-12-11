---
title: "पैसे का समय मूल्य: वर्तमान और भविष्य का मूल्य"
slug: "time-value-of-money"
description: "आज का ₹1 और भविष्य का ₹1 अलग क्यों होते हैं, चक्रवृद्धि और बट्टाकरण (डिस्काउंटिंग) का गणित, और वर्तमान मूल्य कैसे CAGR, XIRR व वास्तविक प्रतिफल का आधार बनता है।"
canonical: "https://markets.fundyourfreedom.in/hi/guides/time-value-of-money/"
lang: "hi"
domain: "concepts"
track: "Numbers and the Maths of Money"
level: "foundation"
prerequisites: []
also_covers: ["वर्तमान मूल्य बनाम भविष्य का मूल्य", "भविष्य के नकदी प्रवाह का बट्टाकरण", "आज का ₹1 कल के ₹1 से उत्तम क्यों है"]
terminal_section: "मार्गदर्शिकाएँ"
terminal_anchor: "/guides/"
last_reviewed: "2026-12-10"
---

# पैसे का समय मूल्य: वर्तमान और भविष्य का मूल्य

*इस मार्गदर्शिका के अंत तक, आप समझ जाएँगे कि आज के ₹1 और बाद के ₹1 में क्या अंतर है, चक्रवृद्धि और बट्टाकरण कैसे वर्तमान व भविष्य के मूल्य को जोड़ते हैं, और यह विचार CAGR, XIRR तथा वास्तविक प्रतिफल जैसे पैमानों का आधार कैसे बनता है।*

रविवार की चाय पर, मीरा अपने भाई अर्जुन के सामने एक विकल्प रखती है: ₹10,000 आज ले लो या ₹10,000 अगले वर्ष।

अर्जुन हँसते हुए कहता है, "अवश्य ही आज दे दो।"

मीरा पूछती है, "क्यों? यह तो वही ₹10,000 का नोट है।"

आज मिले एक रुपये का मूल्य एक वर्ष बाद मिलने वाले उसी रुपये के बराबर नहीं होता। समय बीतने के साथ पैसे की क्षमता बदल जाती है, भले ही नोट पर लिखी संख्या जस की तस रहे।

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="पैसे के समय मूल्य की कार्यप्रणाली">
  <title>पैसे के समय मूल्य की कार्यप्रणाली</title>
  <desc>चक्रवृद्धि कैसे वर्तमान मूल्य को भविष्य के मूल्य में आगे बढ़ाती है, जबकि बट्टाकरण भविष्य के नकदी प्रवाह को खींचकर आज के मूल्य पर ले आता है।</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="time-value-of-money-hi__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="time-value-of-money-hi__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#3730A3" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#3730A3" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="time-value-of-money-hi__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="time-value-of-money-hi__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="time-value-of-money-hi__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="time-value-of-money-hi__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#time-value-of-money-hi__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#time-value-of-money-hi__blurShadow)"/>
  </g>

  <g id="time-value-of-money-hi__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="172" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">पैसे के समय मूल्य की कार्यप्रणाली</text>
    <text x="960" y="226" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.40s;"><rect x="200" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><circle cx="375" cy="362" r="32" fill="#0F766E"/><text x="375" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">1</text><text x="375" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">वर्तमान मूल्य (PV)</text><text x="375" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">आज उपलब्ध धन (उदा.</text><text x="375" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">₹1,00,000)</text></g><line x1="556" y1="580" x2="584" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.60s;"/><polygon points="584,580 572,571 572,589" fill="#64748B" class="svga-late" style="animation-delay:0.60s;"/><g class="svga-btn" style="animation-delay:0.75s;"><rect x="590" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#3730A3" stroke-width="3"/><circle cx="765" cy="362" r="32" fill="#3730A3"/><text x="765" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">2</text><text x="765" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">चक्रवृद्धि (आगे की</text><text x="765" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">ओर)</text><text x="765" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">भविष्य का मूल्य जानने के</text><text x="765" y="577" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">लिए समय के साथ PV को (1 +</text><text x="765" y="611" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">r)^n से गुणा करता है</text></g><line x1="946" y1="580" x2="974" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.95s;"/><polygon points="974,580 962,571 962,589" fill="#64748B" class="svga-late" style="animation-delay:0.95s;"/><g class="svga-btn" style="animation-delay:1.10s;"><rect x="980" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><circle cx="1155" cy="362" r="32" fill="#C2410C"/><text x="1155" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">3</text><text x="1155" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">भविष्य का मूल्य</text><text x="1155" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">(FV)</text><text x="1155" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">भविष्य में कुल प्राप्त</text><text x="1155" y="577" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">राशि (उदा. 10% की दर पर 2</text><text x="1155" y="611" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">वर्ष बाद ₹1,21,000)</text></g><line x1="1336" y1="580" x2="1364" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:1.30s;"/><polygon points="1364,580 1352,571 1352,589" fill="#64748B" class="svga-late" style="animation-delay:1.30s;"/><g class="svga-btn" style="animation-delay:1.45s;"><rect x="1370" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#DC2626" stroke-width="3"/><circle cx="1545" cy="362" r="32" fill="#DC2626"/><text x="1545" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">4</text><text x="1545" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">बट्टाकरण (पीछे की</text><text x="1545" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">ओर)</text><text x="1545" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">आज का समतुल्य मूल्य</text><text x="1545" y="577" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">निकालने के लिए FV को (1 +</text><text x="1545" y="611" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">r)^n से भाग देता है</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">चक्रवृद्धि कैसे वर्तमान मूल्य को भविष्य के मूल्य में आगे बढ़ाती है, जबकि बट्टाकरण भविष्य के नकदी प्रवाह को खींचकर आज के मूल्य पर ले आता है।</figcaption>
</figure>

## तीन कारण क्यों आज का ₹1 कल के ₹1 से उत्तम है

**आज हाथ में रखा एक रुपया भविष्य के उसी रुपये से तीन सरल कारणों से अधिक मूल्यवान है।**

पहला, आज उपलब्ध धन शीघ्र निवेश प्रतिफल कमा सकता है—यहाँ तक कि ₹10,000 को किसी साधारण बचत माध्यम में रखने पर भी शाम तक ब्याज मिलना आरंभ हो जाता है। दूसरा, महँगाई समय के साथ उस रुपये की क्रय शक्ति को घटा देती है। किराने का जो सामान आज ₹1,000 में आता है, कुछ वर्षों बाद उसी के लिए अनिवार्य रूप से अधिक नोट देने पड़ेंगे। तीसरा, भविष्य में मिलने वाले नकद के साथ अनिश्चितता जुड़ी होती है—सदा यह आशंका बनी रहती है कि मिलने वाला भुगतान विलंब से आए या पूरी तरह ही न मिले।

ये तीनों प्रभाव मिलकर **पैसे का समय मूल्य** निश्चित करते हैं। धन शीघ्र प्राप्त होने से आप उसे पहले काम पर लगा सकते हैं और यह आपको घटती क्रय शक्ति से भी बचाता है।

---

## चक्रवृद्धि: धन को आगे बढ़ाना

**भविष्य का मूल्य यह मापता है कि आज का धन एक निश्चित प्रतिफल दर अर्जित करने के बाद समय के साथ कितना बढ़ जाता है।**

मान लीजिए आप किसी खाते में ₹1,00,000 जमा करते हैं जहाँ प्रति वर्ष 10% का लाभ मिलता है (*केवल उदाहरण के लिए*)। एक वर्ष बाद, यह बढ़कर ₹1,10,000 हो जाता है। दूसरे वर्ष में, आपको केवल अपनी आरंभिक पूँजी पर ही 10% नहीं मिलता; वरन उस पूरे ₹1,10,000 पर 10% मिलता है, जिससे ₹11,000 और जुड़कर राशि ₹1,21,000 हो जाती है।

चक्रवृद्धि आपके आरंभिक मूलधन को प्रत्येक वर्ष वृद्धि गुणक से गुणा करती जाती है। क्योंकि आप पिछले प्रतिफल पर भी नया प्रतिफल कमाते हैं, इसलिए राशि जितने अधिक समय तक टिकी रहेगी, उतनी ही गति से बढ़ेगी, जिससे छोटे वार्षिक लाभ भी लंबी अवधि में बड़ी पूँजी बन जाते हैं।

*जिज्ञासु पाठकों के लिए: भविष्य का मूल्य = वर्तमान मूल्य × (1 + r)^n। यहाँ, ₹1,00,000 × (1.10)^2 = ₹1,21,000।*

---

## बट्टाकरण (डिस्काउंटिंग): भविष्य के धन को आज में खींचना

**बट्टाकरण वास्तव में चक्रवृद्धि की उल्टी प्रक्रिया है: यह भविष्य के नकदी प्रवाह को घटाकर उसका आज का वास्तविक मूल्य दर्शाती है।**

यदि कोई आपसे आज से दो वर्ष बाद ₹1,21,000 देने का वचन देता है, और आपकी अपेक्षित प्रतिफल दर 10% प्रति वर्ष है, तो उस भविष्य के वचन का आज क्या मूल्य है? यह जानने के लिए, आप भविष्य के भुगतान को चक्रवृद्धि गुणक से विभाजित करते हैं।

₹1,21,000 को (1.10)^2 से भाग देने पर ठीक ₹1,00,000 प्राप्त होता है। इसलिए दो वर्ष बाद मिलने वाले ₹1,21,000 का 10% बट्टा दर पर **वर्तमान मूल्य** आज ₹1,00,000 है। यदि कोई व्यक्ति दो वर्ष तक ₹1,21,000 की प्रतीक्षा करने के बदले आपको शीघ्र ₹95,000 देने की पेशकश करे, तो बट्टाकरण बताता है कि उस बट्टा दर पर भविष्य का ₹1,21,000 गणितीय रूप से अधिक बड़ा विकल्प है।

| चरण (*केवल उदाहरण के लिए*) | गणना | राशि |
| --- | --- | --- |
| वर्तमान मूल्य (आज) | आरंभिक शेष | ₹1,00,000 |
| वर्ष 1 (10% चक्रवृद्धि पर) | ₹1,00,000 × 1.10 | ₹1,10,000 |
| वर्ष 2 (10% चक्रवृद्धि पर) | ₹1,10,000 × 1.10 | **₹1,21,000** |
| आज के लिए बट्टाकृत मूल्य | ₹1,21,000 ÷ (1.10)^2 | **₹1,00,000** |

---

## यह प्रक्रिया CAGR, XIRR और वास्तविक प्रतिफल को कैसे संचालित करती है

**प्रतिफल का प्रत्येक प्रमुख पैमाना बाज़ार में बिताए गए समय के आधार पर नकदी प्रवाह के समायोजन पर ही निर्मित है।**

चक्रवृद्धि वार्षिक वृद्धि दर (CAGR) कई वर्षों के बिंदु-से-बिंदु लाभ को एक वार्षिक दर में बदल देती है। विस्तारित आंतरिक प्रतिफल दर (XIRR) कई बार आने और जाने वाले नकदी प्रवाह पर बट्टाकरण लागू करती है, जिसमें प्रत्येक भुगतान को उसकी सटीक तिथि के अनुसार भार दिया जाता है—जो मासिक SIP के उचित मूल्यांकन के लिए अत्यंत आवश्यक है।

वास्तविक प्रतिफल पैसे के समय मूल्य के इस विचार को एक कदम और आगे ले जाता है, जहाँ साधारण वृद्धि में से मुद्रास्फीति का प्रभाव घटाया जाता है। ये सभी साधन एक ही मूल समस्या को सुलझाते हैं: समय के अलग-अलग बिंदुओं पर मिलने वाले धन की निष्पक्ष और समान आधार पर तुलना करना।

---

## पैसे के समय मूल्य की गणनाएँ कहाँ भ्रमित करती हैं

- **एकसमान स्थिर दर मान लेना।** वास्तविक जीवन में ब्याज दरें, बाज़ार का प्रतिफल और महँगाई स्थिर रहने के बजाय समय के साथ निरंतर बदलते रहते हैं।
- **करों और शुल्कों की अनदेखी करना।** निवेश की लागत, फंड का व्यय अनुपात और कर उस शुद्ध प्रतिफल को कम कर देते हैं जिसकी समय के साथ चक्रवृद्धि होती है।
- **नकदी प्रवाह के समय को पूरी तरह निश्चित समझना।** बट्टाकरण के सूत्र मान लेते हैं कि निर्धारित भुगतान ठीक समय पर मिल जाएगा, किंतु वास्तविक जीवन में भुगतानों में विलंब हो सकता है या चूक भी हो सकती है।
- **साधारण वृद्धि को क्रय शक्ति समझ बैठना।** भविष्य के मूल्य का आँकड़ा कुल रुपयों में बड़ा दिख सकता है, किंतु यदि महँगाई आपकी वृद्धि दर से अधिक तीव्र गति से बढ़ गई, तो उसकी वास्तविक क्रय शक्ति घट जाएगी।

---

## चाय की मेज़ पर वापसी

मीरा अर्जुन को चाय का कप पकड़ाती है। "तो यदि मैं तुम्हें ₹10,000 आज दूँ या अगले वर्ष, तो यहाँ वास्तविक प्रश्न क्या है?"

अर्जुन मुस्कुराता है। "वास्तविक प्रश्न यह है: मैं अगले 12 महीनों में उस ₹10,000 पर कितना प्रतिफल कमा सकता हूँ, और यदि मैंने प्रतीक्षा की, तो महँगाई मेरी क्रय शक्ति को कितना कम कर देगी?"

---

## याद रखने योग्य एक प्रश्न

*आज के पैसे की तुलना भविष्य के पैसे से करते समय मैं किस प्रतिफल दर या महँगाई दर का अनुमान लगा रहा हूँ?*

**सीधी बात:** पैसे के समय मूल्य को समझने से यह स्पष्ट हो जाता है कि धन की राशि जितना ही उसका समय भी महत्वपूर्ण है, यद्यपि यह भविष्य की मुद्रास्फीति या बाज़ार की ब्याज दरों का पूरी तरह सटीक पूर्वानुमान नहीं लगा सकता।

---

## अपनी समझ परखें

**1. आज मिले ₹10,000 को तीन वर्ष बाद मिलने वाले ₹10,000 की तुलना में सामान्यतः प्राथमिकता क्यों दी जाती है?**

- **A.** आज के पैसे को प्रतिफल कमाने के लिए निवेश किया जा सकता है और यह उन 3 वर्षों में महँगाई की मार से बचता है।
- **B.** दो वर्ष बाद करेंसी नोट कानूनी रूप से अमान्य हो जाते हैं।
- **C.** भविष्य के रुपये कानूनन अपना आधा अंकित मूल्य अपने आप खो देते हैं।
- **D.** निष्क्रिय पड़े रहने पर महँगाई नकद की क्रय शक्ति बढ़ा देती है।

<details><summary>उत्तर देखें</summary>

**A. आज के पैसे को प्रतिफल कमाने के लिए निवेश किया जा सकता है और यह उन 3 वर्षों में महँगाई की मार से बचता है।** — आज के पैसे का एक समय मूल्य होता है: यह शीघ्र प्रतिफल कमा सकता है, और यह समय के साथ क्रय शक्ति घटाने वाले मुद्रास्फीति के जोखिम से बचाता है।

</details>

**2. वित्तीय गणित में बट्टाकरण (डिस्काउंटिंग) क्या है?**

- **A.** किसी निवेश शेष में प्रचार आधारित कैशबैक जोड़ना।
- **B.** भविष्य के नकदी प्रवाह को वृद्धि गुणक से विभाजित करके उसका वर्तमान मूल्य निकालना।
- **C.** त्योहारी बिक्री के दौरान खुदरा छूट घटाना।
- **D.** भविष्य के करों का अनुमान लगाने के लिए वर्तमान धन को ऐतिहासिक प्रतिफल से गुणा करना।

<details><summary>उत्तर देखें</summary>

**B. भविष्य के नकदी प्रवाह को वृद्धि गुणक से विभाजित करके उसका वर्तमान मूल्य निकालना।** — बट्टाकरण चक्रवृद्धि की विपरीत प्रक्रिया है, जिसमें भविष्य की नकद राशि को (1 + r)^n से विभाजित करके आज उसका वर्तमान मूल्य निकाला जाता है।

</details>

**3. यदि ₹1,00,000 वार्षिक चक्रवृद्धि के साथ 10% प्रति वर्ष बढ़ता है (*केवल उदाहरण के लिए*), तो 2 वर्ष बाद इसका भविष्य का मूल्य क्या होगा?**

- **A.** ₹1,10,000
- **B.** ₹1,20,000
- **C.** ₹1,21,000
- **D.** ₹1,33,100

<details><summary>उत्तर देखें</summary>

**C. ₹1,21,000** — वर्ष 1 में ₹1,00,000 बढ़कर ₹1,10,000 हो जाता है। वर्ष 2 में ₹1,10,000 पर 10% (+₹11,000) लाभ मिलता है, जिससे कुल ₹1,21,000 बनता है।

</details>

**4. कौन सा प्रतिफल पैमाना अलग-अलग तिथियों पर होने वाले अनियमित नकदी प्रवाह का मूल्यांकन करने के लिए बट्टाकरण का उपयोग करता है?**

- **A.** साधारण ब्याज दर
- **B.** डिविडेंड यील्ड
- **C.** ट्रेलिंग मूल्य प्रतिफल
- **D.** विस्तारित आंतरिक प्रतिफल दर (XIRR)

<details><summary>उत्तर देखें</summary>

**D. विस्तारित आंतरिक प्रतिफल दर (XIRR)** — XIRR उस एकल बट्टा दर की गणना करता है जो अनियमित तिथियों पर सभी नकदी प्रवाहों के वर्तमान मूल्य को शून्य के बराबर ला देती है।

</details>

---

*यह मार्गदर्शिका केवल सामान्य शैक्षिक उद्देश्य के लिए है। यह बाज़ार और आर्थिक आँकड़ों की कार्यप्रणाली समझाती है और व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।*

### आगे पढ़ें

- **संबंधित मार्गदर्शिकाएँ:** [How to Read a Return: Absolute, CAGR, and XIRR](/hi/guides/absolute-cagr-xirr/) · [Real Returns: What Inflation Does to ₹1 Lakh](/hi/guides/real-returns-inflation/) · [Why Rolling Returns and SIP XIRR Give a Fuller Picture](/hi/guides/rolling-returns-and-sip-xirr/)
- **शब्दावली:** [पैसे का समय मूल्य](/hi/glossary/#time-value-of-money) · [वर्तमान मूल्य](/hi/glossary/#present-value) · [भविष्य का मूल्य](/hi/glossary/#future-value) · [चक्रवृद्धि](/hi/glossary/#compounding) · [बट्टाकरण](/hi/glossary/#discounting) · [चक्रवृद्धि वार्षिक वृद्धि दर (CAGR)](/hi/glossary/#cagr)
