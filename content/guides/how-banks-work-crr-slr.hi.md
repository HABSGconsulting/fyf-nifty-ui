---
title: "बैंक कैसे काम करते हैं: जमा, ऋण, CRR और SLR"
slug: "how-banks-work-crr-slr"
description: "बैंक जमा राशि को ऋण में कैसे बदलते हैं, CRR और SLR जैसी आरक्षित सीमाएँ क्यों बनाई गई हैं, और नकदी उपलब्धता पूरे बैंकिंग तंत्र को कैसे चलायमान रखती है।"
canonical: "https://markets.fundyourfreedom.in/hi/guides/how-banks-work-crr-slr/"
lang: "hi"
domain: "concepts"
track: "Banking, Rates and Bonds"
level: "foundation"
prerequisites: []
also_covers: ["नकद आरक्षित अनुपात (CRR)", "वैधानिक तरलता अनुपात (SLR)", "बैंक जमा, ऋण और तरलता"]
terminal_section: "मार्गदर्शिकाएँ"
terminal_anchor: "/guides/"
last_reviewed: "2026-12-10"
---

# बैंक कैसे काम करते हैं: जमा, ऋण, CRR और SLR

*इस मार्गदर्शिका के अंत तक, आप समझ जाएँगे कि वाणिज्यिक बैंक जमा राशि से ऋण कैसे बनाते हैं, CRR और SLR जैसे सुरक्षा घेरे क्यों आवश्यक हैं, और तरलता कैसे पूरे तंत्र को थामे रखती है।*

कार्यालय के पास चाय की थड़ी पर, देव अपने बचत खाते में ₹50,000 का अंतरण पूरा करता है। "यह सोचकर मन को शांति मिलती है कि यह धन बैंक की तिजोरी में सुरक्षित रखा है," वह कहता है। उसकी सहकर्मी मीरा हँस पड़ती है। "देव, तुम्हारी स्क्रीन का चक्र घूमना बंद होने से पहले ही वह नकदी किसी के गृह ऋण के रूप में बाज़ार में जा चुकी होगी।"

यदि बैंक आपके द्वारा जमा किया गया धन शीघ्र किसी और को उधार दे देता है, तो जब भी आप अपना कार्ड स्वाइप करते हैं, वह आपके खाते की पूरी राशि शीघ्र उपलब्ध कराने का वचन कैसे निभा पाता है?

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="बैंक जमा के ₹100 वास्तव में कहाँ जाते हैं">
  <title>बैंक जमा के ₹100 वास्तव में कहाँ जाते हैं</title>
  <desc>कैसे ₹100 की जमा राशि केंद्रीय बैंक के नकद भंडार, तरल सरकारी बॉन्ड और वाणिज्यिक ऋण में बँट जाती है।</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="how-banks-work-crr-slr-hi__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="how-banks-work-crr-slr-hi__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#3730A3" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#3730A3" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="how-banks-work-crr-slr-hi__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="how-banks-work-crr-slr-hi__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="how-banks-work-crr-slr-hi__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="how-banks-work-crr-slr-hi__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#how-banks-work-crr-slr-hi__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#how-banks-work-crr-slr-hi__blurShadow)"/>
  </g>

  <g id="how-banks-work-crr-slr-hi__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="172" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">बैंक जमा के ₹100 वास्तव में कहाँ जाते हैं</text>
    <text x="960" y="226" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.40s;"><rect x="200" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><circle cx="375" cy="362" r="32" fill="#0F766E"/><text x="375" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">1</text><text x="375" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">ग्राहक की जमा</text><text x="375" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">₹100 बैंक में माँग या</text><text x="375" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">मियादी देनदारी के रूप में</text><text x="375" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">आते हैं।</text></g><line x1="556" y1="580" x2="584" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.60s;"/><polygon points="584,580 572,571 572,589" fill="#64748B" class="svga-late" style="animation-delay:0.60s;"/><g class="svga-btn" style="animation-delay:0.75s;"><rect x="590" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#3730A3" stroke-width="3"/><circle cx="765" cy="362" r="32" fill="#3730A3"/><text x="765" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">2</text><text x="765" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">CRR का हिस्सा</text><text x="765" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">₹4 (4%) बिना किसी ब्याज</text><text x="765" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">के केंद्रीय बैंक के पास</text><text x="765" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">शुद्ध नकदी के रूप में</text><text x="765" y="617" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">सुरक्षित रखे जाते हैं।</text></g><line x1="946" y1="580" x2="974" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.95s;"/><polygon points="974,580 962,571 962,589" fill="#64748B" class="svga-late" style="animation-delay:0.95s;"/><g class="svga-btn" style="animation-delay:1.10s;"><rect x="980" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><circle cx="1155" cy="362" r="32" fill="#C2410C"/><text x="1155" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">3</text><text x="1155" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">SLR का हिस्सा</text><text x="1155" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">₹18 (18%) सुरक्षित सरकारी</text><text x="1155" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">ऋणपत्रों में लगाए जाते</text><text x="1155" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">हैं जो ब्याज अर्जित करते</text><text x="1155" y="617" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">हैं।</text></g><line x1="1336" y1="580" x2="1364" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:1.30s;"/><polygon points="1364,580 1352,571 1352,589" fill="#64748B" class="svga-late" style="animation-delay:1.30s;"/><g class="svga-btn" style="animation-delay:1.45s;"><rect x="1370" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#DC2626" stroke-width="3"/><circle cx="1545" cy="362" r="32" fill="#DC2626"/><text x="1545" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">4</text><text x="1545" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">उधार योग्य कोष</text><text x="1545" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">₹78 (78%) उपभोक्ता ऋण,</text><text x="1545" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">गृह ऋण और व्यापारिक ऋण के</text><text x="1545" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">रूप में बाज़ार में दिए</text><text x="1545" y="617" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">जाते हैं।</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">कैसे ₹100 की जमा राशि केंद्रीय बैंक के नकद भंडार, तरल सरकारी बॉन्ड और वाणिज्यिक ऋण में बँट जाती है।</figcaption>
</figure>

## कोई सुरक्षित लॉकर नहीं

**बैंक कोई ऐसा भंडार नहीं है जहाँ आपके नाम के रुपयों के नोट लोहे की दराज़ में सहेजकर रखे जाते हैं; यह एक वित्तीय मध्यस्थ है जो छोटी अवधि के लिए धन लेता है और लंबी अवधि के लिए उधार देता है।** जब आप बचत या चालू खाते में राशि जमा करते हैं, तो वास्तव में आप वह धन बैंक को उधार दे रहे होते हैं। बैंक को माँगने पर वह धन आपको लौटाना होता है, इसलिए आपकी जमा राशि बैंक के बही-खाते में एक देनदारी बन जाती है।

बैंक इस जमा राशि को उत्पादक संपत्तियों में लगाकर अपनी आय कमाता है: गृह ऋण, व्यापार की कार्यशील पूँजी, वाहन ऋण और सरकारी प्रतिभूतियाँ। क्योंकि ऋण लेने वाले लोग उस ब्याज दर से अधिक चुकाते हैं जो बैंक जमाकर्ताओं को देता है, इसलिए बैंक को इस अंतर (स्प्रेड) से लाभ होता है। किंतु इस व्यवस्था से समय का एक पेंच उत्पन्न होता है। जमाकर्ता किसी भी क्षण अपनी नकदी वापस माँग सकते हैं, जबकि ऋण लेने वाले अपना ऋण चुकाने में दस, पंद्रह या बीस वर्ष का समय ले सकते हैं। समय के इसी अंतर को संपत्ति-देनदारी असंतुलन (एसेट-लायबिलिटी मिसमैच) कहा जाता है।

---

## दोहरे सुरक्षा घेरे: CRR और SLR

**यह सुनिश्चित करने के लिए कि कोई बैंक अपने पास आई पूरी राशि कभी उधार न दे दे, केंद्रीय बैंक ने तरलता के दो अनिवार्य सुरक्षा घेरे निश्चित किए हैं।** यदि कोई नियम न हो, तो अधिक लाभ कमाने की होड़ में कोई आक्रामक बैंक ग्राहकों की 100% जमा राशि ऋण पर चढ़ा सकता है, और यदि एक साथ दस लोग एटीएम पहुँच जाएँ तो उसके पास देने के लिए कुछ नहीं बचेगा। इस अनुशासन को लागू करने वाले दो मुख्य साधन हैं: नकद आरक्षित अनुपात (CRR) और वैधानिक तरलता अनुपात (SLR)।

- **नकद आरक्षित अनुपात (CRR):** यह कुल ग्राहक जमा का वह भाग है जिसे बैंक को केंद्रीय बैंक के पास शुद्ध नकदी के रूप में रखना पड़ता है। इसे किसी कॉर्पोरेट उधारकर्ता को नहीं दिया जा सकता, शेयरों में नहीं लगाया जा सकता, और केंद्रीय बैंक सामान्यतः इस पर कोई ब्याज भी नहीं देता। यह केवल एक ठोस आरक्षित निधि के रूप में रहता है।
- **वैधानिक तरलता अनुपात (SLR):** यह जमा राशि का वह भाग है जिसे बैंक को स्वीकृत, अत्यधिक सुरक्षित और तरल घरेलू संपत्तियों—मुख्य रूप से केंद्र और राज्य सरकार के ऋणपत्रों (बॉन्ड)—में लगाना होता है। CRR के विपरीत, बैंक को इन ऋणपत्रों पर ब्याज मिलता है, किंतु यह धन भी निजी ऋण वितरण के लिए उपलब्ध नहीं होता।

ये दोनों अनुपात मिलकर यह निश्चित करते हैं कि समूचे बैंकिंग तंत्र के धन का एक निश्चित भाग हर समय तत्काल नकदी या तरल सरकारी प्रतिभूतियों में सुरक्षित रहे।

---

## ₹100 पर एक सरल उदाहरण

**यहाँ देखें कि नए जमा हुए ₹100 बैंकिंग व्यवस्था के भीतर किस प्रकार बँटते हैं (*केवल समझने के उद्देश्य से*)।**

मान लेते हैं कि केंद्रीय बैंक ने नकद आरक्षित अनुपात को 4% और वैधानिक तरलता अनुपात को 18% पर निर्धारित किया है।

| जमा का चरण | राशि | यह कहाँ जाती है | इसका उद्देश्य |
| --- | --- | --- | --- |
| कुल ग्राहक जमा | ₹100 | बैंक का तुलन-पत्र (बैलेंस शीट) | आपके प्रति बैंक की देनदारी |
| नकद आरक्षित अनुपात (4%) | ₹4 | केंद्रीय बैंक की नकद तिजोरी | अछूता सुरक्षा घेरा |
| वैधानिक तरलता अनुपात (18%) | ₹18 | केंद्र व राज्य सरकार के ऋणपत्र | सुरक्षित, तरल आरक्षित संपत्तियाँ |
| कुल आरक्षित निधि | ₹22 | कुल अनिवार्य तरलता | अचानक निकासी की स्थिति में तंत्र का बचाव |
| उधार देने योग्य शेष राशि | ₹78 | गृह ऋण, व्यावसायिक ऋण, खुदरा ऋण | बैंक की मुख्य आय अर्जित करने वाली संपत्तियाँ |

उस एकल ₹100 की जमा में से, बैंक विधिवत रूप से केवल ₹78 ही उधार दे सकता है। शेष ₹22 नकद और सरकारी ऋणपत्रों में बने रहते हैं। यदि कोई जमाकर्ता अगले दिन आकर अपने ₹10 वापस माँगता है, तो बैंक को किसी का बीस वर्ष का गृह ऋण वापस नहीं बुलाना पड़ता; वह अपने दैनिक तरल कोष से यह भुगतान कर देता है।

*जिज्ञासु पाठकों के लिए: इन अनुपातों की गणना के लिए उपयोग किए जाने वाले जमा आधार को शुद्ध माँग और समय देनदारियाँ (NDTL) कहा जाता है, जिसमें शीघ्र निकाली जा सकने वाली माँग जमा और सावधि जमा दोनों सम्मिलित होती हैं।*

---

## आरक्षित नियमों के दायरे से बाहर की बातें

- **शोधन-क्षमता (सॉल्वेंसी) बनाम तरलता।** किसी बैंक के पास उसकी कुल देनदारियों से अधिक मूल्य की दीर्घकालिक संपत्तियाँ हो सकती हैं, जिससे कागज़ पर वह पूरी तरह शोधन-क्षम दिखता है। फिर भी, यदि एक ही दोपहर में बहुत सारे जमाकर्ता तत्काल नकदी माँगने लगें और उन संपत्तियों को बेचने से पहले ही बैंक की तरल आरक्षित राशि समाप्त हो जाए, तो वह तरलता के गंभीर संकट में फँस जाता है।
- **स्थिर गुणक की भ्रांति।** पाठ्यपुस्तकें प्रायः दावा करती हैं कि आरक्षित अनुपात एक निश्चित सूत्र के अनुसार मुद्रा का स्वतः विस्तार करते हैं। वास्तव में, आधुनिक वाणिज्यिक बैंक केवल अतिरिक्त आरक्षित नकदी को गुणा करके नहीं, वरन सक्षम उधारकर्ताओं की माँग और पूँजी पर्याप्तता के नियमों के आधार पर ऋण सृजन करते हैं।
- **SLR में शून्य जोखिम मान लेना।** यद्यपि SLR के अंतर्गत रखे गए सरकारी ऋणपत्रों में भुगतान चूकने का जोखिम न के बराबर होता है, किंतु बाज़ार में ब्याज दरों के उतार-चढ़ाव के साथ उनके बाज़ार मूल्य घटते-बढ़ते रहते हैं। लंबी अवधि के बॉन्ड रखने से बैंक पर बॉन्ड के मूल्यों में होने वाले उतार-चढ़ाव का प्रभाव अवश्य पड़ता है।

---

## शाखा की बात पर वापसी

मीरा चाय के कुल्हड़ को थपथपाती है। "तो जब तुम ₹50,000 जमा करते हो, तो उसका एक अंश केंद्रीय बैंक में नकद रहता है, दूसरा अंश सरकारी ऋणपत्र खरीदता है, और शेष राशि ऋण के रूप में बाहर चली जाती है।"

देव धीरे से सिर हिलाता है। "इसका अर्थ है कि मेरा खाता इसलिए सुरक्षित नहीं है कि नोट किसी बक्से में बंद हैं, वरन इसलिए सुरक्षित है क्योंकि हज़ारों जमाकर्ता एक साथ अपना सारा धन कभी वापस नहीं माँगते।"

---

## याद रखने योग्य एक प्रश्न

*बैंकिंग तंत्र का मूल्यांकन करते समय, वास्तविक संकट इस बात का होता है कि उधारकर्ता वर्षों तक ऋण नहीं चुका पाएँगे, या इस बात का कि जमाकर्ता मिनटों में अपनी नकदी वापस माँगने आ खड़े हों?*

**सीधी बात:** CRR और SLR दैनिक तरलता के अनिवार्य सुरक्षा घेरे प्रदान करते हैं, किंतु यदि जमाकर्ताओं का भरोसा पूरी तरह टूट जाए और हर कोई एक साथ अपना धन वापस माँगने लगे, तो कोई भी आरक्षित अनुपात बैंक को बचा नहीं सकता।

---

## अपनी समझ परखें

**1. सामान्य कामकाज के दौरान किसी वाणिज्यिक बैंक के सामने संपत्ति-देनदारी असंतुलन की स्थिति क्यों उत्पन्न होती है?**

- **A.** क्योंकि वह जमाकर्ताओं से कम अवधि के लिए धन लेता है जो कभी भी निकाला जा सकता है, किंतु उधारकर्ताओं को लंबी अवधि के लिए देता है।
- **B.** क्योंकि विधि के अनुसार उसकी कुल देनदारियाँ सदैव उसकी कुल संपत्तियों से अधिक होना अनिवार्य है।
- **C.** क्योंकि ग्राहकों की जमा राशि पर मिलने वाला ब्याज कॉर्पोरेट ऋणों की तुलना में बहुत अधिक होता है।
- **D.** क्योंकि वाणिज्यिक बैंकों को सरकारी ऋणपत्रों में निवेश करने की अनुमति नहीं होती।

<details><summary>उत्तर देखें</summary>

**A. क्योंकि वह जमाकर्ताओं से कम अवधि के लिए धन लेता है जो कभी भी निकाला जा सकता है, किंतु उधारकर्ताओं को लंबी अवधि के लिए देता है।** — बैंकों में संपत्ति-देनदारी का असंतुलन इसलिए होता है क्योंकि ग्राहकों की जमा राशि माँगने पर या अल्प अवधि में शीघ्र लौटानी पड़ सकती है, जबकि व्यापारियों और घर खरीदारों को दिए गए ऋणों की वापसी में कई वर्ष लग जाते हैं।

</details>

**2. नकद आरक्षित अनुपात (CRR) और वैधानिक तरलता अनुपात (SLR) के बीच मुख्य परिचालन अंतर क्या है?**

- **A.** CRR का धन निजी कंपनियों के शेयरों में रखा जाता है, जबकि SLR का धन सोने में रखा जाता है।
- **B.** CRR केंद्रीय बैंक के पास बिना ब्याज वाली शुद्ध नकदी के रूप में रहता है, जबकि SLR सरकारी ऋणपत्रों जैसी तरल संपत्तियों में निवेशित रहता है।
- **C.** CRR केवल सावधि जमा पर लागू होता है, जबकि SLR केवल चालू खातों पर लागू होता है।
- **D.** CRR निजी बैंकों के लिए ऐच्छिक है, जबकि SLR केवल सरकारी बैंकों के लिए अनिवार्य है।

<details><summary>उत्तर देखें</summary>

**B. CRR केंद्रीय बैंक के पास बिना ब्याज वाली शुद्ध नकदी के रूप में रहता है, जबकि SLR सरकारी ऋणपत्रों जैसी तरल संपत्तियों में निवेशित रहता है।** — CRR के अंतर्गत केंद्रीय बैंक के पास बिना ब्याज वाले नकद शेष रखने पड़ते हैं, जबकि SLR के अंतर्गत पात्र तरल प्रतिभूतियों जैसे केंद्र और राज्य सरकार के बॉन्ड में निवेश करना होता है, जिन पर ब्याज मिलता है।

</details>

**3. 4% CRR और 18% SLR के विनियामक नियमों के अंतर्गत, बैंक ₹100 की नई जमा में से कानूनी रूप से कितनी राशि उधार दे सकता है?**

- **A.** ₹100
- **B.** ₹96
- **C.** ₹78
- **D.** ₹22

<details><summary>उत्तर देखें</summary>

**C. ₹78** — अनिवार्य आरक्षित निधि कुल ₹22 बैठती है (₹4 CRR + ₹18 SLR), जिससे बैंक के पास उधार देने के लिए ₹100 की जमा में से ठीक ₹78 बचते हैं।

</details>

**4. वाणिज्यिक बैंक में तरलता का संकट दिवालियापन (अशोधन-क्षमता) के संकट से किस प्रकार भिन्न है?**

- **A.** दिवालिया बैंक के पास अतिरिक्त नकदी होती है, जबकि तरलता संकट वाले बैंक के पास कोई दीर्घकालिक संपत्ति नहीं होती।
- **B.** बैंक शोधन-क्षम हो सकता है यदि उसकी संपत्तियाँ उसके ऋणों से अधिक हों, किंतु फिर भी विफल हो सकता है यदि वह जमाकर्ताओं की निकासी को पूरा करने के लिए शीघ्र नकद न जुटा पाए।
- **C.** दिवालियापन केवल सरकारी खातों को प्रभावित करता है, जबकि तरलता संकट केवल खुदरा एटीएम को प्रभावित करता है।
- **D.** इनमें कोई अंतर नहीं है; दोनों का अर्थ है कि बैंक के ऋणों के हानि ने उसकी पूरी पूँजी को समाप्त कर दिया है।

<details><summary>उत्तर देखें</summary>

**B. बैंक शोधन-क्षम हो सकता है यदि उसकी संपत्तियाँ उसके ऋणों से अधिक हों, किंतु फिर भी विफल हो सकता है यदि वह जमाकर्ताओं की निकासी को पूरा करने के लिए शीघ्र नकद न जुटा पाए।** — एक बैंक तब शोधन-क्षम कहलाता है जब उसकी कुल संपत्तियों का मूल्य उसकी कुल देनदारियों से अधिक होता है। फिर भी, यदि वे संपत्तियाँ दीर्घकालिक ऋणों में बँधी हों और जब जमाकर्ता एक साथ निकासी करने लगें तो उन्हें शीघ्र नकदी में न बदला जा सके, तो बैंक तत्काल तरलता संकट में घिर जाता है।

</details>

---

*यह मार्गदर्शिका केवल सामान्य शैक्षिक उद्देश्य के लिए है। यह बाज़ार और आर्थिक आँकड़ों की कार्यप्रणाली समझाती है और व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।*

### आगे पढ़ें

- **शब्दावली:** [नकद आरक्षित अनुपात (CRR)](/hi/glossary/#cash-reserve-ratio) · [वैधानिक तरलता अनुपात (SLR)](/hi/glossary/#statutory-liquidity-ratio) · [संपत्ति-देनदारी असंतुलन](/hi/glossary/#asset-liability-mismatch) · [शुद्ध माँग और समय देनदारियाँ (NDTL)](/hi/glossary/#net-demand-and-time-liabilities) · [तरलता बनाम शोधन-क्षमता](/hi/glossary/#liquidity-vs-solvency)
