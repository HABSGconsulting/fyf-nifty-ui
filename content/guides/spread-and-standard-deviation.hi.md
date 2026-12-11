---
title: "फैलाव और मानक विचलन: संख्याओं में कितना अंतर आता है"
slug: "spread-and-standard-deviation"
description: "विस्तार, प्रसरण और मानक विचलन किस तरह औसत के चारों ओर आँकड़ों के फैलाव को मापते हैं, इसे रोज़ की संख्याओं के माध्यम से चरण-दर-चरण समझें।"
lang: "hi"
---

# फैलाव और मानक विचलन: संख्याओं में कितना अंतर आता है

मीरा सुबह की चाय पीते हुए अपने यात्रा ऐप को देखती है। "मार्ग A और मार्ग B दोनों से कार्यालय पहुँचने में औसतन ठीक 30 मिनट लगते हैं," वह विक्रम से कहती है।

विक्रम मुँह बनाता है। "मार्ग A में सदा 28 से 32 मिनट के बीच का समय लगता है। मार्ग B में अच्छे दिन पर 10 मिनट लगते हैं, पर यदि चौराहे पर जाम लग जाए तो 50 मिनट लग जाते हैं।"

दो मार्गों का औसत पूरी तरह एक समान है, किंतु एक मार्ग विश्वसनीय है जबकि दूसरा आपकी दिनचर्या बिगाड़ देता है। औसत केवल यह बताता है कि केंद्र कहाँ है, किंतु यह केंद्र के चारों ओर के फैलाव के विषय में कुछ नहीं बताता।

## सबसे सरल माप: विस्तार

**फैलाव को परखने का सबसे त्वरित उपाय सबसे बड़ी और सबसे छोटी संख्या के बीच का अंतर निकालना है।** इस दूरी को विस्तार (रेंज) कहा जाता है।

मार्ग A के लिए यात्रा 28 से 32 मिनट के बीच रहती है, जिससे 4 मिनट का विस्तार मिलता है। मार्ग B के लिए यात्रा 10 से 50 मिनट के बीच झूलती है, जिससे 40 मिनट का विस्तार मिलता है (*केवल उदाहरण के लिए*)। दोनों का औसत 30 मिनट है, किंतु मार्ग B का विस्तार मार्ग A की तुलना में दस गुना अधिक है।

विस्तार ज्ञात करना सरल है, किंतु इसकी एक बड़ी दुर्बलता है। यह केवल दो छोरों को देखता है और उनके बीच के सभी आँकड़ों की उपेक्षा कर देता है। यदि एक दिन पेड़ गिरने के कारण यात्रा में 90 मिनट लग जाएँ, तो पूरा विस्तार अत्यधिक बढ़ जाएगा, भले ही अन्य सभी दिनों में यात्रा ठीक 30 मिनट की रही हो। पूरी यात्रा को समझने के लिए, हमें यह मापना होगा कि प्रत्येक अवलोकन केंद्र से कितनी दूरी पर स्थित है।

---

## केंद्र से दूरी

**एक श्रेष्ठ उपाय यह देखना है कि प्रत्येक अलग संख्या औसत से कितनी दूरी पर है।** प्रत्येक मार्ग के लिए पाँच सुबह की यात्राओं को देखें (*केवल उदाहरण के लिए*)।

| दिन | मार्ग A (मिनट) | मार्ग B (मिनट) |
| --- | --- | --- |
| सोमवार | 28 | 10 |
| मंगलवार | 29 | 20 |
| बुधवार | 30 | 30 |
| गुरुवार | 31 | 40 |
| शुक्रवार | 32 | 50 |
| **औसत (माध्य)** | **30** | **30** |

मार्ग A के लिए 30 मिनट के औसत से दूरियाँ −2, −1, 0, +1 और +2 हैं। मार्ग B के लिए दूरियाँ −20, −10, 0, +10 और +20 हैं।

यदि आप केवल इन दूरियों को जोड़ते हैं, तो ऋणात्मक दूरियाँ धनात्मक दूरियों को समाप्त कर देती हैं, जिससे प्रत्येक बार परिणाम शून्य ही बचता है। यह निरस्तीकरण वास्तविक हलचल को छिपा देता है। ऋणात्मक संख्याओं द्वारा धनात्मक संख्याओं के प्रभाव को मिटाने से रोकने के लिए सांख्यिकीविद प्रत्येक दूरी का वर्ग (स्क्वायर) करते हैं।

---

## वर्गित अंतरालों से मानक विचलन तक

**प्रसरण (वैरिएंस) इन वर्गित दूरियों का औसत होता है, और मानक विचलन संख्या को पुनः मूल इकाई में ले आता है।** वर्ग करने से प्रत्येक दूरी धनात्मक बन जाती है, किंतु यह इकाई को मिनट से बदलकर "वर्ग मिनट" कर देती है, जिसे आम बातचीत में कोई उपयोग नहीं करता।

सामान्य मिनटों पर लौटने के लिए आप प्रसरण का वर्गमूल (स्क्वायर रूट) लेते हैं। वह अंतिम संख्या मानक विचलन कहलाती है, जिसे प्रायः ग्रीक अक्षर σ (सिग्मा) द्वारा दर्शाया जाता है।

मार्ग A के लिए गणना इस प्रकार होती है:

- 30 से दूरियाँ −2, −1, 0, +1, +2 हैं।
- प्रत्येक दूरी का वर्ग करें: 4, 1, 0, 1, 4।
- वर्गों का योग करें: 4 + 1 + 0 + 1 + 4 = 10।
- प्रसरण ज्ञात करने के लिए 5 दिनों से भाग दें: 10 ÷ 5 = 2।
- 2 का वर्गमूल निकालें: लगभग 1.41 मिनट।

अब मार्ग B को देखें:

- 30 से दूरियाँ −20, −10, 0, +10, +20 हैं।
- प्रत्येक दूरी का वर्ग करें: 400, 100, 0, 100, 400।
- वर्गों का योग करें: 400 + 100 + 0 + 100 + 400 = 1000।
- प्रसरण ज्ञात करने के लिए 5 दिनों से भाग दें: 1000 ÷ 5 = 200।
- 200 का वर्गमूल निकालें: लगभग 14.14 मिनट।

*जिज्ञासु पाठकों के लिए: अवलोकनों की संख्या से भाग देने पर संपूर्ण जनसंख्या का प्रसरण मिलता है। जब एक बड़े समूह से लिए गए छोटे नमूने पर कार्य किया जाता है, तो प्रामाणिक पुस्तकें नमूने के पूर्वाग्रह को सुधारने के लिए कुल संख्या से एक कम (n − 1) से भाग देती हैं।*

- **असामान्य चरम मानों (आउटलायर्स) के प्रति संवेदनशीलता।** क्योंकि औसत निकालने से पहले दूरियों का वर्ग किया जाता है, इसलिए एक भी असामान्य मान मानक विचलन को सामान्य उतार-चढ़ाव की तुलना में कहीं अधिक ऊपर खींच लेता है।
- **समानता की धारणा।** मानक विचलन औसत से ऊपर और औसत से नीचे के उतार-चढ़ाव को समान रूप से चौड़ा मानता है, किंतु शेयर बाज़ार की गिरावट या चिकित्सालय की कतारों जैसी वास्तविक स्थितियाँ प्रायः किसी एक दिशा में अधिक झुकी होती हैं।
- **औसत के पैमाने की उपेक्षा।** ₹10 का मानक विचलन ₹20 की वस्तु के लिए बहुत बड़ा है, किंतु ₹1,00,000 की वस्तु के लिए नगण्य है; फैलाव को सदा मूल स्तर के संदर्भ में ही समझा जाना चाहिए।
- **स्वरूप को छिपाना।** दो आँकड़ा-समूहों का मानक विचलन पूरी तरह समान हो सकता है, फिर भी उनका स्वरूप पूरी तरह भिन्न हो सकता है, जैसे कि एक सहज जमाव बनाम दो अलग-अलग झुंड।

विक्रम मीरा के नैपकिन पर लिखी संख्याओं को देखता है। "मार्ग A का मानक विचलन लगभग 1.4 मिनट है, जबकि मार्ग B में 14 मिनट का भारी अंतर आता है।"

मीरा अपनी कलम रख देती है। "औसतन दोनों मार्गों पर 30 मिनट लगते हैं, किंतु मार्ग B में दस गुना अधिक फैलाव है।"

"जिसका अर्थ है कि मार्ग B पर," विक्रम हँसते हुए कहता है, "औसत दिन वह दिन है जो वास्तव में कभी आता ही नहीं।"

जब कोई औसत संभालना सहज दिखाई दे, तो उस मध्य स्तर के चारों ओर मानक विचलन का फैलाव कितना चौड़ा है?

मानक विचलन यह मापता है कि पुराने आँकड़े अपने औसत के चारों ओर कितने फैले हुए हैं, किंतु यह इस बात का आश्वासन नहीं दे सकता कि आने वाले कल की वास्तविकता पुरानी सीमाओं के भीतर ही रहेगी।

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;">
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="fyf_visual__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="fyf_visual__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#C2410C" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#C2410C" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="fyf_visual__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="fyf_visual__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="fyf_visual__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  
  <g id="fyf_visual__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#fyf_visual__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#fyf_visual__blurShadow)"/>
  </g>

  <g id="fyf_visual__panel" class="svga-rise">
    <rect x="220" y="110" width="1480" height="860" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="205" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="48" font-weight="900" fill="#1E293B">फैलाव की तुलना: मार्ग A बनाम मार्ग B</text>
    <text x="960" y="258" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="26" font-weight="600" fill="#64748B"></text>
    <line x1="340" y1="790" x2="1580" y2="790" stroke="#D6CBB8" stroke-width="3"/>
    <g><rect x="421" y="748" width="148" height="42" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.55s;"/><text x="495" y="728" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:0.80s;">4</text><text x="495" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">मार्ग A (विस्तार)</text></g><g><rect x="731" y="370" width="148" height="420" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:0.90s;"/><text x="805" y="350" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.15s;">40</text><text x="805" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">मार्ग B (विस्तार)</text></g><g><rect x="1041" y="762" width="148" height="28" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.25s;"/><text x="1115" y="742" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.50s;">1.41</text><text x="1115" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">मार्ग A (मानक विचलन)</text></g><g><rect x="1351" y="642" width="148" height="148" rx="18" fill="#0F766E" class="svga-candle" style="animation-delay:1.60s;"/><text x="1425" y="622" text-anchor="middle" font-family="Inter, Nirmala UI, sans-serif" font-size="40" font-weight="900" fill="#0F766E" class="svga-late" style="animation-delay:1.85s;">14.14</text><text x="1425" y="842" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="30" font-weight="700" fill="#1E293B">मार्ग B (मानक विचलन)</text></g>
  </g>
</svg>

*एक समान 30 मिनट का औसत रखने वाले दो यात्रा मार्गों के फैलाव की तुलना।*
