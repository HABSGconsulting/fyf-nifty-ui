---
title: "इंप्लाइड बनाम रियलाइज़्ड वोलैटिलिटी: इंडिया VIX वास्तव में क्या मापता है"
slug: "implied-vs-realised-volatility-india-vix"
description: "इंडिया VIX किस बात का मूल्य निश्चित करता है, इसे सरल दैनिक और मासिक संख्याओं में कैसे बदलें, और अपेक्षित अस्थिरता वास्तविक अस्थिरता से कैसे भिन्न है।"
canonical: "https://markets.fundyourfreedom.in/hi/guides/implied-vs-realised-volatility-india-vix/"
lang: "hi"
track: "Volatility & Risk"
terminal_section: "अस्थिरता और जोखिम"
terminal_anchor: "/#volRiskSection"
last_reviewed: "2026-12-09"
domain: "markets"
level: "applied"
prerequisites: ["annualising-returns-and-volatility", "bell-curve-normal-distribution", "options-basics", "risk-volatility-and-loss"]
also_covers: ["India VIX Explained", "Fear Gauge vs Historical Volatility", "30-Day Expected Market Swing"]
---

# इंप्लाइड बनाम रियलाइज़्ड वोलैटिलिटी: इंडिया VIX वास्तव में क्या मापता है

*इस मार्गदर्शिका को पढ़ने के बाद आप जान जाएँगे कि इंडिया VIX किस चीज़ का मूल्य निश्चित कर रहा है, इसे सरल संख्याओं में कैसे बदलें, और यह वास्तव में हुई अस्थिरता से कैसे भिन्न है।*

रात्रि भोजन पर कबीर के पिता समाचार से दृष्टि उठाते हैं। "VIX चढ़ गया, डर लौट आया है।" कबीर अपने फ़ोन पर देखता है। इंडिया VIX 16 दिखा रहा है (*उदाहरण संख्या*)। वह पूछता है, "क्या यह ऊँचा है? और यह माप क्या रहा है?"

---

## सुरक्षा का मूल्य

**इंडिया VIX वह मूल्य है जो ऑप्शंस बाज़ार अगले लगभग एक महीने में निफ्टी की बड़ी चालों से सुरक्षा के लिए माँगता है।** यह वार्षिक प्रतिशत में दिखाया जाता है। यह यह नहीं बताता कि बाज़ार किधर जाएगा। यह इस बात का मूल्य निश्चित करता है कि ऑप्शंस बाज़ार यात्रा को कितना ऊबड़-खाबड़ मान रहा है।

एक [ऑप्शन](/hi/glossary/#options) खरीदार को निश्चित मूल्य पर खरीदने या बेचने का अधिकार देता है, बाध्यता नहीं। इसे बीमा की तरह समझें। जब मार्ग अधिक जोखिम भरा दिखता है, तो बीमाकर्ता अधिक प्रीमियम माँगते हैं। जब मार्ग शांत दिखता है, तो प्रीमियम घटता है। VIX वह प्रीमियम है, और [इंप्लाइड वोलैटिलिटी](/hi/glossary/#implied-volatility) उसके भीतर छिपा अपेक्षित उतार-चढ़ाव है।

---

<!-- FYF_KEY_VISUAL_START -->
<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="इंप्लाइड बनाम रियलाइज़्ड वोलैटिलिटी">
  <title>इंप्लाइड बनाम रियलाइज़्ड वोलैटिलिटी</title>
  <desc>भविष्य की ओर देखने वाली इंप्लाइड वोलैटिलिटी (VIX) और अतीत की चालों को मापने वाली रियलाइज़्ड वोलैटिलिटी में अंतर।</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="implied-vs-realised-volatility-india-vix-hi__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="implied-vs-realised-volatility-india-vix-hi__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="implied-vs-realised-volatility-india-vix-hi__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="implied-vs-realised-volatility-india-vix-hi__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="implied-vs-realised-volatility-india-vix-hi__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="implied-vs-realised-volatility-india-vix-hi__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#implied-vs-realised-volatility-india-vix-hi__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#implied-vs-realised-volatility-india-vix-hi__blurShadow)"/>
  </g>

  <g id="implied-vs-realised-volatility-india-vix-hi__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="168" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">इंप्लाइड बनाम रियलाइज़्ड वोलैटिलिटी</text>
    <text x="960" y="218" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.45s;"><rect x="210" y="290" width="710" height="620" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><rect x="210" y="290" width="710" height="82" rx="24" fill="#0F766E" fill-opacity="0.14"/><text x="565" y="342" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="32" font-weight="900" fill="#0F766E"></text></g>
    <g class="svga-btn" style="animation-delay:0.80s;"><rect x="1000" y="290" width="710" height="620" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><rect x="1000" y="290" width="710" height="82" rx="24" fill="#C2410C" fill-opacity="0.14"/><text x="1355" y="342" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="32" font-weight="900" fill="#C2410C"></text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">भविष्य की ओर देखने वाली इंप्लाइड वोलैटिलिटी (VIX) और अतीत की चालों को मापने वाली रियलाइज़्ड वोलैटिलिटी में अंतर।</figcaption>
</figure>
<!-- FYF_KEY_VISUAL_END -->

## VIX को सरल संख्याओं में बदलना

**दो सरल नियम VIX को पढ़ने योग्य बनाते हैं।** VIX वार्षिक आँकड़ा है, इसलिए इसे नीचे बाँटें:

- **मासिक:** VIX ÷ 3.5। 16 पर यह लगभग 4.6% होता है।
- **दैनिक:** VIX ÷ 16। 16 पर यह लगभग 1% होता है।

अतः 16 का VIX संकेत देता है कि लगभग तीन में से दो महीनों में निफ्टी अपने आरंभिक स्तर से लगभग ±4.6% के भीतर बंद हो सकता है, और लगभग तीन में से एक महीना इससे बड़ा हो सकता है। दैनिक चाल का सामान्य आकार लगभग 1% है।

*जिज्ञासु पाठकों के लिए: अस्थिरता समय के वर्गमूल के साथ बढ़ती है। 12 महीनों का वर्गमूल लगभग 3.5 है, और 252 व्यापारिक दिनों का वर्गमूल लगभग 16 है।*

---

## वास्तव में क्या हुआ

**रियलाइज़्ड वोलैटिलिटी वही माप है, पर बीते समय पर ली गई।** यह देखती है कि निफ्टी वास्तव में कितना हिला। मान लीजिए पिछले महीने की दैनिक चालों का औसत आकार 0.9% था। इसे 16 से गुणा करें तो लगभग 14% वार्षिक मिलता है।

| | इंप्लाइड (VIX) | रियलाइज़्ड |
| --- | --- | --- |
| देखता है | आगे की ओर | पीछे की ओर |
| उदाहरण | 16 | 14 |
| स्रोत | ऑप्शन मूल्य | वास्तविक मूल्य चालें |

**यह तालिका प्रीमियम की जाँच नहीं है।** यह आज के आगे देखने वाले VIX को पिछले महीने की पीछे देखने वाली चाल के सामने रखती है। उचित जाँच एक तिथि के VIX की तुलना अगले महीने में हुई वास्तविक अस्थिरता से करती है। साइट पर अवधियाँ भी अलग हैं: यह मार्गदर्शिका लगभग एक महीना लेती है, दैनिक मानक विचलन मार्गदर्शिका 20 सत्र लेती है, और टर्मिनल का शंकु अपनी अवधियाँ उपयोग करता है।

---

## प्रीमियम का विचार

**बीमा प्रायः औसत दावे से अधिक महँगा होता है, और VIX भी प्रायः ऐसा ही व्यवहार करता है।** ऑप्शन बेचने वाले अचानक झटकों के लिए अतिरिक्त मूल्य चाहते हैं, इसलिए इंप्लाइड वोलैटिलिटी कई बार बाद में हुई वास्तविक अस्थिरता से ऊपर रही है। यह एक सामान्य पैटर्न है, हर अवधि का नियम नहीं। किसी वास्तविक झटके में रियलाइज़्ड वोलैटिलिटी इससे आगे निकल सकती है। इसे परखने का पैटर्न मानें, निर्भर रहने का नियम नहीं।

---

## VIX क्या नहीं बता सकता

- **दिशा।** VIX बताता है कितना चौड़ा, यह नहीं कि किधर। देखें [दिशा बनाम विस्तार](/hi/guides/direction-vs-width-market-temperament/)।
- **भारी पूँछ।** "तीन में से दो" का आँकड़ा सरल घंटी वक्र मानता है। वास्तविक बाज़ार में उससे अधिक बड़े झटके आते हैं, इसलिए ये पट्टियाँ [भारी पूँछ](/hi/glossary/#fat-tails) को कम आँकती हैं।
- **घटना की अवधियाँ।** बजट जैसी ज्ञात घटना से पहले सुरक्षा अधिक महँगी होती है क्योंकि अनिश्चितता एक दिन में सिमट जाती है। घटना से पहले VIX चढ़ सकता है और बाद में गिर सकता है, भले ही बाज़ार में बहुत कुछ न बदले।

---

## भोजन की मेज़ पर वापसी

कबीर पिता से कहता है। "VIX अगले महीने की सुरक्षा का मूल्य मापता है। 16 पर यह किसी भी दिशा में लगभग 4.6% का सीमा दिखाता है। 'डर' तो केवल समाचार वाचक का नाम है।"

पिता मुस्कराते हैं। "तो यह प्रीमियम है, भविष्यवाणी नहीं।"

---

## याद रखने योग्य एक प्रश्न

*जब कोई कहे कि VIX चढ़ा है, तो कौन-सा मूल्य बदला, और वह कितना आगे देख रहा है?*

**सीधी बात:** VIX बताता है कि ऑप्शंस बाज़ार आज क्या मूल्य ले रहा है। यह नहीं बता सकता कि आगे क्या होगा, या वह मूल्य उचित सिद्ध होगा या नहीं।

**टर्मिनल पर देखें:** [अस्थिरता और जोखिम](/#volRiskSection)

---

*यह मार्गदर्शिका केवल सामान्य शैक्षिक उद्देश्य के लिए है और व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है। ऑप्शंस और अन्य डेरिवेटिव में हानि का जोखिम होता है, और यह मार्गदर्शिका व्यापार को प्रोत्साहित नहीं करती।*

### आगे पढ़ें

- **संबंधित मार्गदर्शिकाएँ:** [सामान्य शोर बनाम वास्तविक चाल: दैनिक मानक विचलन पढ़ना](/hi/guides/daily-standard-deviation-sigma/) · [निवेशक, हेजर, सट्टेबाज़ और आर्बिट्रेजर: फ्यूचर्स नकद बाज़ार के पास क्यों रहते हैं](/hi/guides/futures-hedgers-speculators-arbitrageurs/)
- **शब्दकोश पद:** [ऑप्शन](/hi/glossary/#options) · [इंप्लाइड वोलैटिलिटी](/hi/glossary/#implied-volatility) · [रियलाइज़्ड वोलैटिलिटी](/hi/glossary/#realised-volatility) · [इंडिया VIX](/hi/glossary/#india-vix) · [भारी पूँछ](/hi/glossary/#fat-tails)
