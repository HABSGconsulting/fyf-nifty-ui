---
title: "रेपो दर: इसका अर्थ और ऋणों व जमा योजनाओं तक इसका प्रभाव"
slug: "repo-rate-explained"
description: "आरबीआई की रेपो दर का सरल अर्थ क्या है, बैंक नीतिगत दरों के बदलाव को ऋण और सावधि जमा (FD) तक कैसे पहुँचाते हैं, और इस बदलाव में समय क्यों लगता है।"
canonical: "https://markets.fundyourfreedom.in/hi/guides/repo-rate-explained/"
lang: "hi"
domain: "data"
track: "Interest Rates and Bonds"
level: "applied"
prerequisites: []
also_covers: ["आरबीआई नीतिगत रेपो दर", "गृह ऋण और सावधि जमा तक मौद्रिक प्रभाव", "बाह्य मानक से जुड़ी दरें (EBLR)"]
terminal_section: "दरें और नकदी उपलब्धता"
terminal_anchor: "/economy/"
last_reviewed: "2026-12-11"
---

# रेपो दर: इसका अर्थ और ऋणों व जमा योजनाओं तक इसका प्रभाव

*इस मार्गदर्शिका के अंत तक, आप समझ जाएँगे कि रेपो दर किस बात का मापदंड है, यह केंद्रीय बैंक से निकलकर आपके ऋणों और सावधि जमा तक कैसे पहुँचती है, और यह यात्रा शीघ्र क्यों नहीं होती।*

रविवार की सुबह देव ने अपने टैबलेट से नज़रें उठाईं। "आरबीआई ने कल रेपो दर में 0.25 प्रतिशत अंक की कटौती की है," उसने कहा। "तो क्या मेरे गृह ऋण की ईएमआई कल से ही कम हो जाएगी?"

मीरा ने चाय का घूँट रोकते हुए पूछा। "और अगले सप्ताह मेरी सावधि जमा (FD) के नवीनीकरण पर कम ब्याज मिलेगा? या बैंक इसमें अपना मनमाना समय लगाते हैं?"

समाचारों में यह घोषणा शीघ्र प्रभावी लगती है। किंतु वास्तविक बैंक खातों में शेष राशि कई परतों वाली व्यवस्था से होकर अलग-अलग समय पर बदलती है।

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="दर संचरण का मार्ग">
  <title>दर संचरण का मार्ग</title>
  <desc>नीतिगत रेपो दर में बदलाव बैंकिंग प्रणाली से होते हुए खुदरा उधारकर्ताओं और जमाकर्ताओं तक कैसे पहुँचते हैं।</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="repo-rate-explained-hi__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="repo-rate-explained-hi__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#3730A3" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#3730A3" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="repo-rate-explained-hi__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="repo-rate-explained-hi__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="repo-rate-explained-hi__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="repo-rate-explained-hi__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#repo-rate-explained-hi__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#repo-rate-explained-hi__blurShadow)"/>
  </g>

  <g id="repo-rate-explained-hi__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="172" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">दर संचरण का मार्ग</text>
    <text x="960" y="226" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.40s;"><rect x="200" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><circle cx="375" cy="362" r="32" fill="#0F766E"/><text x="375" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">1</text><text x="375" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">केंद्रीय बैंक का</text><text x="375" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">निर्णय</text><text x="375" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">आरबीआई की मौद्रिक नीति</text><text x="375" y="577" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">समिति थोक रेपो दर में</text><text x="375" y="611" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">बदलाव करती है</text></g><line x1="556" y1="580" x2="584" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.60s;"/><polygon points="584,580 572,571 572,589" fill="#64748B" class="svga-late" style="animation-delay:0.60s;"/><g class="svga-btn" style="animation-delay:0.75s;"><rect x="590" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#3730A3" stroke-width="3"/><circle cx="765" cy="362" r="32" fill="#3730A3"/><text x="765" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">2</text><text x="765" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">ओवरनाइट मुद्रा</text><text x="765" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">बाज़ार</text><text x="765" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">अंतर-बैंक उधार लागत तय</text><text x="765" y="577" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">दायरे के भीतर बदलती है</text></g><line x1="946" y1="580" x2="974" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.95s;"/><polygon points="974,580 962,571 962,589" fill="#64748B" class="svga-late" style="animation-delay:0.95s;"/><g class="svga-btn" style="animation-delay:1.10s;"><rect x="980" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><circle cx="1155" cy="362" r="32" fill="#C2410C"/><text x="1155" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">3</text><text x="1155" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">बाह्य मानक का</text><text x="1155" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">नवीनीकरण</text><text x="1155" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">परिवर्तनशील खुदरा ऋण दरें</text><text x="1155" y="577" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">तिमाही तिथियों पर बदलती</text><text x="1155" y="611" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">हैं</text></g><line x1="1336" y1="580" x2="1364" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:1.30s;"/><polygon points="1364,580 1352,571 1352,589" fill="#64748B" class="svga-late" style="animation-delay:1.30s;"/><g class="svga-btn" style="animation-delay:1.45s;"><rect x="1370" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#DC2626" stroke-width="3"/><circle cx="1545" cy="362" r="32" fill="#DC2626"/><text x="1545" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">4</text><text x="1545" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">नई जमा दरों का</text><text x="1545" y="476" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">पुनर्निर्धारण</text><text x="1545" y="543" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">बैंक नकदी परिस्थितियों के</text><text x="1545" y="577" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">अनुसार नई सावधि जमा दरें</text><text x="1545" y="611" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">तय करते हैं</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">नीतिगत रेपो दर में बदलाव बैंकिंग प्रणाली से होते हुए खुदरा उधारकर्ताओं और जमाकर्ताओं तक कैसे पहुँचते हैं।</figcaption>
</figure>

## अल्पकालिक नकदी का मूल्य

**रेपो दर वह ब्याज दर है जिस पर भारतीय रिज़र्व बैंक सरकारी प्रतिभूतियों के बदले वाणिज्यिक बैंकों को अल्पकालिक ऋण देता है।** "रेपो" का अर्थ पुनर्खरीद समझौता (रीपरचेज एग्रीमेंट) होता है। जब वाणिज्यिक बैंकों को अल्पकालिक नकदी की कमी का सामना करना पड़ता है, तो वे केंद्रीय बैंक के पास सरकारी पत्र गिरवी रखते हैं, आज नकदी प्राप्त करते हैं, और पूर्व-सहमति वाली दर पर उन प्रतिभूतियों को अगले दिन वापस खरीदने का वचन देते हैं।

जब केंद्रीय बैंक इस दर में बदलाव करता है, तो पूरी बैंकिंग प्रणाली में थोक नकदी की मूल लागत बदल जाती है। यदि थोक पूँजी महँगी होती है, तो बैंक अपने लाभ के अनुपात को सुरक्षित रखने के लिए खुदरा ऋण दरों को बढ़ा देते हैं। यदि थोक पूँजी सस्ती हो जाती है, तो बाज़ार की प्रतिस्पर्धा ऋण दरों को नीचे खींचती है। नीतिगत दर कोई सामान्य उपभोक्ता मूल्य नहीं है; यह वह मुख्य नल है जो पूरी व्यवस्था में थोक नकदी के प्रवाह को नियंत्रित करता है।

---

## यह आँकड़ा कैसे निश्चित होता है

**रेपो दर का निर्धारण भारतीय रिज़र्व बैंक की मौद्रिक नीति समिति (MPC) करती है और इसकी घोषणा प्रत्येक दो माह में होती है।** मौद्रिक नीति समिति मुद्रास्फीति के आँकड़ों, आर्थिक वृद्धि के संकेतों और वैश्विक वित्तीय परिस्थितियों की समीक्षा के लिए हर दो महीने में बैठक करती है। छह सदस्यीय समिति नीतिगत बदलावों पर मतदान करती है, और यह निर्णय सार्वजनिक होते ही प्रभावी हो जाता है।

यद्यपि यह लक्ष्य दर निश्चित बैठकों के बाद विशिष्ट चरणों में बदलती है, किंतु जिस दैनिक दर पर बैंक आपस में रात भर के लिए उधार लेते और देते हैं, वह इसके आसपास एक निश्चित दायरे में घटती-बढ़ती रहती है। आरबीआई दैनिक नकदी प्रबंधन से यह सुनिश्चित करता है कि भारित-औसत ओवरनाइट कॉल मनी दरें इस घोषित मानक के निकट ही टिकी रहें।

---

## केंद्रीय बैंक से आम नागरिक की जेब तक

**आरबीआई के निर्णय से लेकर आपकी पासबुक तक पहुँचने की इस यात्रा को मौद्रिक संचरण (ट्रांसमिशन) कहते हैं, और विभिन्न उत्पादों में इसकी गति अलग-अलग होती है।** परिवर्तनशील दर वाले खुदरा ऋण—जैसे व्यक्तिगत गृह ऋण—रेपो दर जैसे बाह्य मानकों से जुड़े होते हैं। यह नियम इसलिए बनाए गए हैं ताकि दरों में बदलाव शीघ्र और स्पष्ट रूप से लागू हो सके।

इसके विपरीत, सावधि जमा (FD) में बदलाव एक अलग गति से होता है। बैंकों के पास पुरानी निश्चित दरों पर बंधी हुई जमा राशि का संचित कोष होता है। बैंक उस पैसे पर ब्याज भुगतान घटा नहीं सकता जो उसने 3 वर्ष के लिए पहले ही ले रखा है; वह केवल नई आने वाली जमा राशियों की दरों में बदलाव कर सकता है। क्योंकि बैंक की पूँजी की कुल लागत धीरे-धीरे बदलती है, इसलिए सावधि जमा के मूल्यों में बदलाव प्रायः नीतिगत घोषणा के कुछ समय बाद दिखाई देता है।

| उत्पाद | सामान्य मानक जुड़ाव | संचरण की सामान्य गति (*केवल उदाहरण के लिए*) | दर कटौती का प्रभाव |
| --- | --- | --- | --- |
| परिवर्तनशील गृह ऋण | प्रत्यक्ष बाह्य मानक | तीव्र (प्रायः 3 माह के भीतर) | ईएमआई या ऋण अवधि घटती है |
| नई सावधि जमा | बैंक की संपत्ति-देनदारी समिति | मध्यम (कुछ सप्ताह से कुछ माह) | नए समझौतों पर कम प्रतिफल मिलता है |
| पुरानी सावधि जमा | अनुबंधित निश्चित दर | शून्य | परिपक्वता तक कोई परिवर्तन नहीं |

मान लीजिए कि ₹50 लाख का एक परिवर्तनशील गृह ऋण है (*केवल उदाहरण के लिए*)। यदि बाह्य मानक में 0.50 प्रतिशत अंक की गिरावट आती है, तो अगली तिमाही नवीनीकरण तिथि पर उधारकर्ता की नाममात्र दर नीचे आ जाती है। इसके परिणामस्वरूप या तो उधारकर्ता की मासिक किस्त घट जाती है या फिर सामान्यतः उसके ऋण की अवधि कम हो जाती है।

*जिज्ञासु पाठकों के लिए: संचरण की गति पूरी प्रणाली में उपलब्ध नकदी पर भी निर्भर करती है। जब बैंकों के पास अतिरिक्त तरलता होती है, तो दरों में कटौती शीघ्रता से पहुँचती है; जब नई जमा पूँजी की कमी होती है, तो नीतिगत दरें घटने के बाद भी बैंक सावधि जमा पर ऊँचा प्रतिफल बनाए रखते हैं।*

---

## रेपो दर किन बातों को नियंत्रित नहीं करती

- **तत्काल बदलाव का भ्रम।** नीतिगत दर में बदलाव होते ही अगली सुबह आपके गृह ऋण की दर नहीं बदलती। अधिकांश खुदरा ऋण समझौतों में हर तिमाही पर दर बदलने का नियम होता है, जिसका अर्थ है कि आपकी दर पहले से निश्चित कैलेंडर चक्र पर ही बदलेगी।
- **दोनों ओर समान गति का भ्रम।** अपने शुद्ध ब्याज अंतर को सुरक्षित रखने के लिए बैंक ऐतिहासिक रूप से ऋण दरों में वृद्धि शीघ्र लागू करते हैं, जबकि दरों में कटौती का लाभ धीमी गति से देते हैं; जमाकर्ताओं के साथ वे इसका ठीक उल्टा करते हैं।
- **सभी ऋण रेपो दर से जुड़े होने का भ्रम।** फंड आधारित ऋण दर की सीमांत लागत (MCLR) या बेस रेट जैसे आंतरिक मानकों से जुड़े पुराने ऋण आधुनिक बाह्य मानक वाले ऋणों की तुलना में बहुत धीमी गति से बदलते हैं।
- **सावधि जमा में बीच में बदलाव का भ्रम।** 3 वर्ष के लिए अनुबंधित सावधि जमा अपनी पूरी अवधि के दौरान रेपो दर के उतार-चढ़ाव से पूरी तरह सुरक्षित रहती है। नई दर केवल नई जमा या नवीनीकरण पर ही लागू होती है।

---

## बालकनी की चर्चा पर वापसी

मीरा ने अपनी जमा रसीद देखी। "इसका अर्थ है कि मेरी वर्तमान सावधि जमा पर अगले वर्ष परिपक्वता तक निश्चित दर से ही ब्याज मिलता रहेगा। केवल नया नवीनीकरण ही उस समय की प्रचलित दर पर होगा।"

देव ने अपने ऋण का विवरण खोला। "और मेरे गृह ऋण की दर इस सोमवार को नहीं, वरन अगली निश्चित तिमाही तिथि पर बदलेगी।"

"केंद्रीय बैंक मुख्य वॉल्व घुमाता है," मीरा मुस्कुराई, "किंतु पाइपों की लंबाई सबकी अपनी-अपनी होती है।"

---

## याद रखने योग्य एक प्रश्न

*क्या मेरा ऋण या मेरी बचत सीधे किसी बाह्य मानक से जुड़ी है, और इसकी अगली निश्चित नवीनीकरण तिथि कब है?*

**सीधी बात:** रेपो दर पर दृष्टि रखने से यह स्पष्ट होता है कि पूरी अर्थव्यवस्था में ऋण की लागत क्यों बदलती है, किंतु यह भविष्य की मुद्रास्फीति, समिति के आगामी निर्णयों या आपके बैंक की अपनी मूल्य नीतियों का पूर्वानुमान नहीं लगा सकती।

**टर्मिनल पर देखें:** [दरें और नकदी उपलब्धता](/economy/)

---

## अपनी समझ परखें

**1. जब आरबीआई रेपो दर में कटौती करता है, तो 6 महीने पहले कराई गई 3-वर्षीय सक्रिय सावधि जमा (FD) पर सीधा क्या प्रभाव पड़ता है?**

- **A.** अगले ही दिन ब्याज दर शीघ्र घट जाती है।
- **B.** जमा की समय-सीमा अपने आप बढ़ जाती है।
- **C.** परिपक्वता तक इसकी अनुबंधित ब्याज दर में कोई परिवर्तन नहीं होता।
- **D.** बैंक अर्जित ब्याज के अंतर की राशि वापस कर देता है।

<details><summary>उत्तर देखें</summary>

**C. परिपक्वता तक इसकी अनुबंधित ब्याज दर में कोई परिवर्तन नहीं होता।** — वर्तमान सावधि जमा एक निश्चित ब्याज दर वाला अनुबंध होता है। रेपो दर में बदलाव नई जमाओं और नवीनीकरण पर प्रभाव डालते हैं, पहले से जारी अनुबंधों पर नहीं।

</details>

**2. रेपो दर पर उधार लेते समय वाणिज्यिक बैंक आरबीआई को प्राथमिक रूप से कौन सी गिरवी संपत्ति प्रदान करते हैं?**

- **A.** कंपनियों की अचल संपत्ति
- **B.** सरकारी प्रतिभूतियाँ
- **C.** कमर्शियल पेपर
- **D.** खुदरा ऋणों की प्राप्तियाँ

<details><summary>उत्तर देखें</summary>

**B. सरकारी प्रतिभूतियाँ** — पुनर्खरीद समझौते (रेपो) में, वाणिज्यिक बैंक अल्पकालिक नकदी के बदले केंद्रीय बैंक के पास मान्य सरकारी प्रतिभूतियों को गिरवी रखते हैं।

</details>

**3. बाह्य मानक से जुड़े गृह ऋण की ब्याज दर आरबीआई की कटौती वाली सुबह ही क्यों नहीं घट जाती?**

- **A.** बैंकों को ब्याज दरें कम करने की कानूनी अनुमति नहीं होती।
- **B.** बाह्य मानक वाले ऋण एक निश्चित चक्र पर बदलते हैं, जो प्रायः तिमाही होता है।
- **C.** आरबीआई को प्रत्येक व्यक्तिगत उधारकर्ता की दर कटौती को स्वीकृति देनी होती है।
- **D.** गृह ऋण की दरें केवल तभी बदलती हैं जब संपत्ति बाज़ार के मूल्यांकन में गिरावट आती है।

<details><summary>उत्तर देखें</summary>

**B. बाह्य मानक वाले ऋण एक निश्चित चक्र पर बदलते हैं, जो प्रायः तिमाही होता है।** — बाह्य मानकों से जुड़े खुदरा ऋणों में एक पूर्व-निर्धारित समय चक्र निश्चित होता है (सामान्यतः प्रत्येक 3 माह में कम से कम एक बार), जिसका अर्थ है कि नई दरें अगले अनुबंधित चक्र पर ही लागू होती हैं।

</details>

---

*यह मार्गदर्शिका केवल सामान्य शैक्षिक उद्देश्य के लिए है। यह बाज़ार और आर्थिक आँकड़ों की कार्यप्रणाली समझाती है और व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।*

### आगे पढ़ें

- **शब्दावली:** [रेपो दर](/hi/glossary/#repo-rate) · [मौद्रिक नीति समिति](/hi/glossary/#monetary-policy-committee) · [मौद्रिक संचरण](/hi/glossary/#monetary-transmission) · [बाह्य मानक से जुड़ी दर](/hi/glossary/#external-benchmark-linked-rate) · [सावधि जमा](/hi/glossary/#fixed-deposit) · [शुद्ध ब्याज अंतर](/hi/glossary/#net-interest-margin)
