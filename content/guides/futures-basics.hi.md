---
title: "वायदा अनुबंध (फ्यूचर्स): लॉट, समाप्ति, मार्जिन और मार्क-टू-मार्केट"
slug: "futures-basics"
description: "फ्यूचर्स अनुबंध क्या है, लॉट का आकार, समाप्ति तिथि और मार्जिन कैसे काम करते हैं, और मार्क-टू-मार्केट दैनिक लाभ और हानि का नकद निपटान क्यों करता है।"
canonical: "https://markets.fundyourfreedom.in/hi/guides/futures-basics/"
lang: "hi"
domain: "concepts"
track: "Derivatives Basics"
level: "foundation"
prerequisites: []
also_covers: ["शेयर और सूचकांक फ्यूचर्स की व्याख्या", "लॉट आकार, समाप्ति और MTM निपटान", "फ्यूचर्स मार्जिन की मूल बातें"]
terminal_section: "मार्गदर्शिकाएँ"
terminal_anchor: "/guides/"
last_reviewed: "2026-12-10"
---

# वायदा अनुबंध (फ्यूचर्स): लॉट, समाप्ति, मार्जिन और मार्क-टू-मार्केट

*इस मार्गदर्शिका के अंत तक, आप समझ जाएँगे कि फ्यूचर्स अनुबंध क्या दर्शाता है, मार्जिन लीवरेज की सुविधा कैसे देता है, और दैनिक मार्क-टू-मार्केट निपटान कैसे कार्य करता है।*

सुबह की चाय पर देव अपने फ़ोन की ओर संकेत करता है। "मैंने अगले महीने के निफ्टी फ्यूचर्स खरीदे थे, पर दलाल ने शाम तक खाते से नकद राशि काट ली।" तरुण अपनी चाय से दृष्टि उठाकर देखता है। "यदि अनुबंध अगले महीने समाप्त होना है, तो आज तुम्हारे खाते से नकदी क्यों जा रही है?"

फ्यूचर्स सौदा भविष्य के लिए एक भाव पर सहमति बनाता है, किंतु शेयर बाज़ार हर दोपहर मूल्य के अंतर का निपटान करता है। इसका कारण समझने के लिए चार सरल अंगों को अलग-अलग समझना होगा।

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="दैनिक मार्क-टू-मार्केट चक्र">
  <title>दैनिक मार्क-टू-मार्केट चक्र</title>
  <desc>प्रत्येक सत्र के अंत में दैनिक मार्क-टू-मार्केट (MTM) निपटान मूल्य के अंतर को कैसे चुकता करता है।</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="futures-basics-hi__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="futures-basics-hi__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#3730A3" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#3730A3" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="futures-basics-hi__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="futures-basics-hi__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="futures-basics-hi__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="futures-basics-hi__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#futures-basics-hi__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#futures-basics-hi__blurShadow)"/>
  </g>

  <g id="futures-basics-hi__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="172" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">दैनिक मार्क-टू-मार्केट चक्र</text>
    <text x="960" y="226" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.40s;"><rect x="200" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><circle cx="375" cy="362" r="32" fill="#0F766E"/><text x="375" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">1</text><text x="375" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">सौदा प्रवेश</text><text x="375" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">खरीदार एक पूरा लॉट</text><text x="375" y="545" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">(₹1,00,000 मूल्य)</text><text x="375" y="575" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">नियंत्रित करने के लिए</text><text x="375" y="605" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">आरंभिक मार्जिन (उदा.</text><text x="375" y="635" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">₹20,000) जमा करता है।</text></g><line x1="556" y1="580" x2="584" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.60s;"/><polygon points="584,580 572,571 572,589" fill="#64748B" class="svga-late" style="animation-delay:0.60s;"/><g class="svga-btn" style="animation-delay:0.75s;"><rect x="590" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#3730A3" stroke-width="3"/><circle cx="765" cy="362" r="32" fill="#3730A3"/><text x="765" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">2</text><text x="765" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">सत्र की समाप्ति</text><text x="765" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">शेयर बाज़ार सभी अनुबंधों</text><text x="765" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">के लिए दिन के आधिकारिक</text><text x="765" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">बंद निपटान मूल्य की गणना</text><text x="765" y="617" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">करता है।</text></g><line x1="946" y1="580" x2="974" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.95s;"/><polygon points="974,580 962,571 962,589" fill="#64748B" class="svga-late" style="animation-delay:0.95s;"/><g class="svga-btn" style="animation-delay:1.10s;"><rect x="980" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><circle cx="1155" cy="362" r="32" fill="#C2410C"/><text x="1155" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">3</text><text x="1155" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">MTM की गणना</text><text x="1155" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">दिन का लाभ या हानि = (आज</text><text x="1155" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">का बंद भाव − कल का बंद</text><text x="1155" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">भाव) × लॉट आकार।</text></g><line x1="1336" y1="580" x2="1364" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:1.30s;"/><polygon points="1364,580 1352,571 1352,589" fill="#64748B" class="svga-late" style="animation-delay:1.30s;"/><g class="svga-btn" style="animation-delay:1.45s;"><rect x="1370" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#DC2626" stroke-width="3"/><circle cx="1545" cy="362" r="32" fill="#DC2626"/><text x="1545" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">4</text><text x="1545" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">नकद प्रवाह निपटान</text><text x="1545" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">लाभ मार्जिन खाते में जोड़</text><text x="1545" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">दिया जाता है; हानि अगले</text><text x="1545" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">सत्र के खुलने से पहले</text><text x="1545" y="617" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">तुरंत काट ली जाती है।</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">प्रत्येक सत्र के अंत में दैनिक मार्क-टू-मार्केट (MTM) निपटान मूल्य के अंतर को कैसे चुकता करता है।</figcaption>
</figure>

## एक निश्चित तिथि वाला वचन

**फ्यूचर्स अनुबंध भविष्य की एक सहमति वाली तिथि पर, पहले से निश्चित भाव पर किसी अंतर्निहित संपत्ति को खरीदने या बेचने का एक कानूनी समझौता है।** यह अंतर्निहित संपत्ति कोई शेयर सूचकांक, किसी कंपनी का शेयर या कोई कमोडिटी हो सकती है। नकद बाज़ार में सामान्य शेयर खरीदने के विपरीत, सौदा होते ही आपको संपत्ति की वास्तविक सुपुर्दगी शीघ्र नहीं मिलती।

इसके स्थान पर, आप आज ही खरीद या बिक्री का भाव निश्चित कर लेते हैं। दो बाज़ार प्रतिभागी आमने-सामने होते हैं: खरीदार उस भाव पर भुगतान करने का वचन देता है, जबकि विक्रेता उसी भाव पर सुपुर्दगी देने का वचन देता है। जब अनुबंध अपनी समाप्ति तिथि पर पहुँचता है, तब यह दायित्व पूरा होता है।

---

## चार मूलभूत अंग

**शेयर बाज़ार में चलने वाला प्रत्येक फ्यूचर्स अनुबंध मानक होता है, जो चार स्पष्ट नियमों से बँधा होता है ताकि कोई भी इसमें सरलता से व्यापार कर सके।**

- **अंतर्निहित संपत्ति:** वह मूल मानक संपत्ति जिसका भाव यह अनुबंध दर्शाता है, जैसे कोई सूचकांक या किसी कंपनी का शेयर।
- **लॉट का आकार:** आप केवल एक इकाई नहीं खरीद सकते। बाज़ार एक न्यूनतम निश्चित मात्रा निश्चित करता है, जैसे 50 इकाइयाँ या 500 इकाइयाँ, जिसे लॉट आकार कहा जाता है।
- **समाप्ति तिथि:** प्रत्येक अनुबंध की एक निश्चित अवधि होती है। भारत में इक्विटी सूचकांक और शेयर फ्यूचर्स सामान्यतः अनुबंध महीने के एक निश्चित गुरुवार को समाप्त होते हैं।
- **अनुबंध का कुल मूल्य:** सौदे का संपूर्ण वित्तीय सीमा, जिसे लॉट आकार को फ्यूचर्स मूल्य से गुणा करके निकाला जाता है।

यदि किसी शेयर का फ्यूचर्स भाव ₹2,000 है और लॉट का आकार 50 शेयर है, तो अनुबंध का कुल मूल्य ₹1,00,000 होगा (*केवल उदाहरण के लिए*)। बाज़ार में चल रहा पूरा जोखिम इसी पूरी राशि पर होता है।

---

## मार्जिन और लीवरेज

**अनुबंध में प्रवेश करने के लिए आपको अनुबंध का पूरा मूल्य जमा नहीं करना होता; आप सुरक्षा के रूप में केवल एक राशि जमा करते हैं जिसे मार्जिन कहा जाता है।** शेयर बाज़ार भुगतान में चूक से बचने के लिए यह अग्रिम मार्जिन अनिवार्य करता है। यह सामान्यतः अनुबंध के कुल मूल्य का एक छोटा भाग होता है, जैसे 20%।

₹1,00,000 के अनुबंध मूल्य पर 20% का आरंभिक मार्जिन ₹20,000 जमा करने की माँग करता है। इससे लीवरेज उत्पन्न होता है। अपने खाते में ₹20,000 रखकर आप ₹1,00,000 मूल्य की संपत्ति को नियंत्रित करते हैं। यदि अंतर्निहित संपत्ति का भाव 2% बदलता है, तो लाभ या हानि की गणना केवल आपके ₹20,000 पर नहीं, वरन पूरे ₹1,00,000 के अनुबंध मूल्य पर की जाती है।

---

## व्यवहार में मार्क-टू-मार्केट

**शेयर बाज़ार प्रत्येक व्यवसायी सत्र के अंत में मार्क-टू-मार्केट (MTM) निपटान के माध्यम से लाभ और हानि की गणना करता है।** लेखा-जोखा चुकता करने के लिए समाप्ति तिथि तक प्रतीक्षा करने के स्थान पर, समाशोधन गृह (क्लियरिंग हाउस) हर शाम आधिकारिक बंद भाव पर प्रत्येक प्रतिभागी के खाते का पुनर्मूल्यांकन करता है।

यहाँ ₹2,000 पर खरीदे गए 50 इकाइयों के एक अनुबंध वाले निवेशक का दो दिनों का काल्पनिक क्रम दिया गया है (*केवल उदाहरण के लिए*):

| दिन | घटना | बंद भाव | दिन की चाल | दैनिक MTM नकद प्रवाह | मार्जिन शेष |
| --- | --- | --- | --- | --- | --- |
| आरंभ | 1 लॉट (50 इकाइयाँ) खरीदा | ₹2,000 | — | ₹20,000 जमा किए | ₹20,000 |
| दिन 1 | बाज़ार चढ़ा | ₹2,040 | +₹40 प्रति इकाई | +₹2,000 खाते में जुड़े | ₹22,000 |
| दिन 2 | बाज़ार गिरा | ₹1,980 | −₹60 प्रति इकाई | −₹3,000 खाते से कटे | ₹19,000 |

दिन 1 पर बंद भाव ₹2,000 से बढ़कर ₹2,040 हो जाता है। 50 इकाइयों पर ₹40 प्रति इकाई का लाभ होता है, जिससे सीधे खाते में ₹2,000 की राशि जुड़ जाती है। नया मार्जिन शेष ₹22,000 हो जाता है।

दिन 2 पर अनुबंध ₹1,980 पर बंद होता है। पिछले दिन के बंद भाव की तुलना में भाव ₹60 नीचे आ गया। 50 इकाइयों पर यह ₹3,000 की दैनिक हानि के बराबर है। दलाल मार्जिन शेष से ₹3,000 निकाल लेता है, जिससे शेष ₹19,000 रह जाता है।

प्रत्येक नए दिन की शुरुआत पिछले दिन के अंतिम निपटान मूल्य से नए सिरे से होती है।

---

## फ्यूचर्स आपको किस बात से नहीं बचा सकते

- **दैनिक नकदी का घर्षण:** क्योंकि MTM निपटान हर दिन होता है, इसलिए आपकी स्थिति के विपरीत दिन के भीतर आने वाला एक अस्थायी झटका भी मार्जिन कॉल ला सकता है। इससे आपको अतिरिक्त नकदी डालने या भविष्य के किसी भी सुधार से पहले ही सौदे से बाहर कर दिए जाने के लिए विवश होना पड़ता है।
- **बढ़ी हुई हानि:** लीवरेज दोनों दिशाओं में समान रूप से प्रभाव को बड़ा कर देता है। ₹1,00,000 के अनुबंध मूल्य पर 5% की गिरावट ₹5,000 समाप्त कर देती है, जो आपके ₹20,000 के आरंभिक मार्जिन पर सीधे 25% की हानि है।
- **समाप्ति के साथ मूल्य का अंतर:** फ्यूचर्स अनुबंध का भाव प्रायः नकद बाज़ार भाव से थोड़ा ऊपर या नीचे रहता है। यह अंतर, जिसे वायदा-नकद अंतर (बेसिस) कहा जाता है, घटता-बढ़ता रहता है और समाप्ति पर शून्य हो जाता है।
- **अनुबंध आगे ले जाने (रोलओवर) की लागत:** फ्यूचर्स अनुबंध अनिश्चित काल तक नहीं चलता। समाप्ति के बाद भी स्थिति बनाए रखने के लिए वर्तमान अनुबंध को बंद करके अगले महीने का अनुबंध खोलना पड़ता है, जिससे लेन-देन शुल्क और संभावित मूल्य-अंतर की लागत वहन करनी पड़ती है।

---

## चाय की दुकान पर वापसी

देव चाय की चुस्की लेता है। "तो मेरा अनुबंध समाप्ति तिथि तक चलता है, पर मेरे लाभ या हानि का निपटान हर दोपहर नकद में हो जाता है।" तरुण सिर हिलाता है। "शेयर बाज़ार यह देखने के लिए अगले महीने तक नहीं रुकेगा कि तुम आज की गिरावट की भरपाई कर सकते हो या नहीं।"

---

## याद रखने योग्य एक प्रश्न

*यदि इस फ्यूचर्स स्थिति में आज केवल 3% की गिरावट आती है, तो शाम तक मेरे जमा मार्जिन का कितना भाग समाप्त हो जाएगा?*

**सीधी बात:** दैनिक मार्क-टू-मार्केट निपटान पूरे शेयर बाज़ार में दोनों पक्षों की सुरक्षा सुनिश्चित करता है, किंतु यह अल्पावधि के मूल्य उतार-चढ़ाव को अनुबंध धारक के लिए तुरंत वाला नकद हानि में बदल देता है।

---

## अपनी समझ परखें

**1. फ्यूचर्स अनुबंध के लिए दैनिक मार्क-टू-मार्केट (MTM) निपटान के दौरान क्या होता है?**

- **A.** शेयर बाज़ार किसी भी पैसे को जोड़ने या काटने से पहले अनुबंध की समाप्ति तक प्रतीक्षा करता है।
- **B.** दैनिक मूल्य का लाभ या हानि हर शाम नकद रूप में व्यापारी के खाते में जोड़ी या काटी जाती है।
- **C.** खरीदार हर दिन विक्रेता को नकद में अनुबंध का पूरा मूल्य चुकाता है।
- **D.** यदि बाज़ार गिरता है तो अनुबंध का लॉट आकार अपने आप घट जाता है।

<details><summary>उत्तर देखें</summary>

**B. दैनिक मूल्य का लाभ या हानि हर शाम नकद रूप में व्यापारी के खाते में जोड़ी या काटी जाती है।** — MTM अनुबंध को प्रतिदिन बंद भाव पर पुनर्निर्धारित करता है, जिससे खरीदारों और विक्रेताओं के बीच नकदी का आदान-प्रदान होता रहता है और महीने भर कोई डिफ़ॉल्ट जोखिम इकट्ठा नहीं होता।

</details>

**2. यदि किसी अनुबंध का लॉट आकार 100 शेयर है और वह ₹1,500 पर व्यापार कर रहा है, तो अनुबंध का कुल मूल्य क्या है?**

- **A.** ₹15,000
- **B.** ₹15,00,000
- **C.** ₹1,50,000
- **D.** ₹150

<details><summary>उत्तर देखें</summary>

**C. ₹1,50,000** — अनुबंध का मूल्य लॉट आकार को फ्यूचर्स भाव से गुणा करने पर प्राप्त होता है: 100 × ₹1,500 = ₹1,50,000।

</details>

**3. अंतर्निहित सूचकांक में 2% की गिरावट फ्यूचर्स व्यापारी की जमा राशि को 2% से अधिक क्यों कम कर देती है?**

- **A.** जब भी बाज़ार गिरता है, फ्यूचर्स अनुबंध चक्रवृद्धि अर्थदंड लगाते हैं।
- **B.** लीवरेज के कारण: आरंभिक मार्जिन जमा राशि अनुबंध के कुल मूल्य का केवल एक छोटा सा अंश होती है।
- **C.** भाव नीचे जाने पर बाज़ार लॉट के आकार को दोगुना कर देता है।
- **D.** व्यापार रुक जाने से दलाल वास्तविक सूचकांक मूल्य की गणना नहीं कर पाता।

<details><summary>उत्तर देखें</summary>

**B. लीवरेज के कारण: आरंभिक मार्जिन जमा राशि अनुबंध के कुल मूल्य का केवल एक छोटा सा अंश होती है।** — क्योंकि व्यापारी मार्जिन के रूप में अनुबंध मूल्य का केवल एक छोटा अंश जमा करता है, इसलिए पूरे वित्तीय दायरे पर हुआ प्रतिशत बदलाव जमा पूँजी पर बहुत बड़े प्रतिशत बदलाव में बदल जाता है।

</details>

**4. यदि MTM घाटे के कारण व्यापारी का मार्जिन शेष शेयर बाज़ार की न्यूनतम आवश्यकता से नीचे गिर जाता है, तो क्या होना आवश्यक है?**

- **A.** अनुबंध अपने आप अगले वर्ष के लिए आगे बढ़ जाता है।
- **B.** विक्रेता को इस अंतर के लिए खरीदार के दलाल को भुगतान करना होगा।
- **C.** अनुबंध बिना किसी नकद प्रवाह के एक ऑप्शन में बदल जाता है।
- **D.** व्यापारी को अतिरिक्त नकदी जमा करने के लिए मार्जिन कॉल मिलता है या उसकी स्थिति बंद कर दी जाती है।

<details><summary>उत्तर देखें</summary>

**D. व्यापारी को अतिरिक्त नकदी जमा करने के लिए मार्जिन कॉल मिलता है या उसकी स्थिति बंद कर दी जाती है।** — जब हानि मार्जिन कुशन को आवश्यक सीमा से नीचे घटा देती है, तो दलाल सौदे को बनाए रखने के लिए शीघ्र धन जमा करने हेतु मार्जिन कॉल जारी करता है।

</details>

---

*यह मार्गदर्शिका केवल सामान्य शैक्षिक उद्देश्य के लिए है। यह बाज़ार और आर्थिक आँकड़ों की कार्यप्रणाली समझाती है और व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।*

### आगे पढ़ें

- **संबंधित मार्गदर्शिकाएँ:** [Investors, Hedgers, Speculators, and Arbitrageurs: Why Futures Stay Close to Spot](/hi/guides/futures-hedgers-speculators-arbitrageurs/)
- **शब्दावली:** [फ्यूचर्स अनुबंध](/hi/glossary/#futures-contract) · [लॉट का आकार](/hi/glossary/#lot-size) · [समाप्ति तिथि](/hi/glossary/#expiry-date) · [मार्क-टू-मार्केट](/hi/glossary/#mark-to-market) · [आरंभिक मार्जिन](/hi/glossary/#initial-margin) · [लीवरेज](/hi/glossary/#leverage)
