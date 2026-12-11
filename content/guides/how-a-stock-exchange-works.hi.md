---
title: "शेयर बाज़ार कैसे काम करता है: आदेश से लेकर निपटान तक"
slug: "how-a-stock-exchange-works"
description: "एक सौदा आपके फ़ोन से निकलकर एक्सचेंज की ऑर्डर बुक, क्लियरिंग और नेटिंग से होता हुआ आपके डीमैट खाते में अंतिम निपटान तक कैसे पहुँचता है।"
canonical: "https://markets.fundyourfreedom.in/hi/guides/how-a-stock-exchange-works/"
lang: "hi"
domain: "concepts"
track: "Market Structure and Valuation"
level: "foundation"
prerequisites: []
also_covers: ["ऑर्डर मिलान और क्लियरिंग", "भारत में T+1 सौदा निपटान", "NSE, BSE और क्लियरिंग निगमों की भूमिका"]
terminal_section: "मार्गदर्शिकाएँ"
terminal_anchor: "/guides/"
last_reviewed: "2026-12-10"
---

# शेयर बाज़ार कैसे काम करता है: आदेश से लेकर निपटान तक

*इस गाइड के अंत तक, आप जान जाएँगे कि जब आप ख़रीदने या बेचने का बटन दबाते हैं तो क्या होता है, दूसरी ओर से शेयर मिलना कौन सुनिश्चित करता है, और एक सौदा ऑर्डर मिलान से डीमैट में शेयर आने तक कैसे आगे बढ़ता है।*

कार्यालय में चाय के विश्राम के दौरान, अर्जुन अपना फ़ोन देखता है। "मैंने सुबह 10:15 बजे ख़रीदने का बटन दबाया था, और ऐप ने शीघ्र सौदा पूरा दिखा दिया। तो अब ये शेयर मेरे हो गए, उचित है ना?"

मीरा चाय की चुस्की लेती है। "मूल्य तो उसी क्षण निश्चित हो गया था। किंतु शेयर अभी तुम्हारे डीमैट खाते में नहीं आए हैं।"

स्क्रीन पर दिखी पुष्टि एक पूर्ण ख़रीद जैसी लगती है, फिर भी वित्तीय तंत्र के भीतर की यात्रा अभी आरंभ ही हुई होती है।

---

<figure class="fyf-key-visual" style="margin:1.5rem 0;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" style="width:100%;height:auto;display:block;border-radius:14px;" role="img" aria-label="भारत में शेयर सौदे का पूरा चक्र">
  <title>भारत में शेयर सौदे का पूरा चक्र</title>
  <desc>आदेश देने से लेकर अंतिम स्वामित्व मिलने तक एक शेयर सौदे के चार मुख्य चरण।</desc>
  <style><![CDATA[.svga-rise{animation:svgaRise .9s ease both}.svga-ma{stroke-dasharray:1;stroke-dashoffset:1;animation:svgaDraw 2.2s ease-out both}.svga-late{animation:svgaFadeIn .6s ease-out both}.svga-btn{animation:svgaSlideUp .7s ease-out both}@keyframes svgaRise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}@keyframes svgaFadeIn{from{opacity:0}to{opacity:1}}@keyframes svgaDraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes svgaSlideUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}]]></style>
  <defs>
    <radialGradient id="how-a-stock-exchange-works-hi__studio" cx="1000" cy="520" r="1100" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#FAF6EE"/>
      <stop offset="0.55" stop-color="#F4EDE1"/>
      <stop offset="1" stop-color="#EAE0CE"/>
    </radialGradient>
    <radialGradient id="how-a-stock-exchange-works-hi__screenGlow" cx="980" cy="560" r="620" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(980 560) scale(0.85 1) translate(-980 -560)">
      <stop offset="0" stop-color="#3730A3" stop-opacity="0.18"/>
      <stop offset="0.55" stop-color="#3730A3" stop-opacity="0.06"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="how-a-stock-exchange-works-hi__floorGlow" cx="960" cy="1010" r="430" gradientUnits="userSpaceOnUse"
                    gradientTransform="translate(960 1010) scale(1 0.12) translate(-960 -1010)">
      <stop offset="0" stop-color="#DCEBFF" stop-opacity="0.34"/>
      <stop offset="1" stop-color="#DCEBFF" stop-opacity="0"/>
    </radialGradient>
    <filter id="how-a-stock-exchange-works-hi__blurBig" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="12"/>
    </filter>
    <filter id="how-a-stock-exchange-works-hi__blurShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="26"/>
    </filter>
    </defs>
  <g id="how-a-stock-exchange-works-hi__ambientGroup" class="svga-amb">
    <rect width="1920" height="1080" fill="url(#how-a-stock-exchange-works-hi__screenGlow)"/>
    <ellipse cx="1010" cy="1010" rx="300" ry="30" fill="#000000" fill-opacity="0.55" filter="url(#how-a-stock-exchange-works-hi__blurShadow)"/>
  </g>

  <g id="how-a-stock-exchange-works-hi__panel" class="svga-rise">
    <rect x="140" y="80" width="1640" height="920" rx="34" fill="#FFFFFF" stroke="#D6CBB8" stroke-width="3"/>
    <text x="960" y="172" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="46" font-weight="900" fill="#1E293B">भारत में शेयर सौदे का पूरा चक्र</text>
    <text x="960" y="226" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="25" font-weight="600" fill="#64748B"></text>
    <g class="svga-btn" style="animation-delay:0.40s;"><rect x="200" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#0F766E" stroke-width="3"/><circle cx="375" cy="362" r="32" fill="#0F766E"/><text x="375" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">1</text><text x="375" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">ऑर्डर मिलान</text><text x="375" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">दलाल ख़रीद/बिक्री के</text><text x="375" y="545" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">आदेशों को मूल्य-समय</text><text x="375" y="575" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">प्राथमिकता के आधार पर</text><text x="375" y="605" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">निष्पादित करने के लिए</text><text x="375" y="635" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">NSE/BSE मिलान इंजन को</text><text x="375" y="665" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">भेजता है।</text></g><line x1="556" y1="580" x2="584" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.60s;"/><polygon points="584,580 572,571 572,589" fill="#64748B" class="svga-late" style="animation-delay:0.60s;"/><g class="svga-btn" style="animation-delay:0.75s;"><rect x="590" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#3730A3" stroke-width="3"/><circle cx="765" cy="362" r="32" fill="#3730A3"/><text x="765" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">2</text><text x="765" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">नोवेशन</text><text x="765" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">क्लियरिंग निगम केंद्रीय</text><text x="765" y="549" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">प्रतिपक्ष बनकर दोनों</text><text x="765" y="583" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">पक्षों के लिए सौदे की</text><text x="765" y="617" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="23" font-weight="600" fill="#64748B">गारंटी लेता है।</text></g><line x1="946" y1="580" x2="974" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:0.95s;"/><polygon points="974,580 962,571 962,589" fill="#64748B" class="svga-late" style="animation-delay:0.95s;"/><g class="svga-btn" style="animation-delay:1.10s;"><rect x="980" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#C2410C" stroke-width="3"/><circle cx="1155" cy="362" r="32" fill="#C2410C"/><text x="1155" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">3</text><text x="1155" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">नेटिंग</text><text x="1155" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">सभी सदस्यों के ख़रीद और</text><text x="1155" y="545" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">बिक्री के दायित्वों का</text><text x="1155" y="575" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">समायोजन करके एक शुद्ध नकद</text><text x="1155" y="605" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">और शेयर शेष निकाला जाता</text><text x="1155" y="635" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">है।</text></g><line x1="1336" y1="580" x2="1364" y2="580" stroke="#64748B" stroke-width="4" class="svga-late" style="animation-delay:1.30s;"/><polygon points="1364,580 1352,571 1352,589" fill="#64748B" class="svga-late" style="animation-delay:1.30s;"/><g class="svga-btn" style="animation-delay:1.45s;"><rect x="1370" y="300" width="350" height="560" rx="24" fill="#FBF8F3" stroke="#DC2626" stroke-width="3"/><circle cx="1545" cy="362" r="32" fill="#DC2626"/><text x="1545" y="373" text-anchor="middle" font-family="Inter, sans-serif" font-size="30" font-weight="900" fill="#FFFFFF">4</text><text x="1545" y="442" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="27" font-weight="900" fill="#1E293B">T+1 निपटान</text><text x="1545" y="515" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">क्लियरिंग बैंकों के</text><text x="1545" y="545" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">माध्यम से नकदी का</text><text x="1545" y="575" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">हस्तांतरण होता है और NSDL</text><text x="1545" y="605" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">या CDSL द्वारा</text><text x="1545" y="635" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">इलेक्ट्रॉनिक शेयर आपके</text><text x="1545" y="665" text-anchor="middle" font-family="Nirmala UI, Inter, sans-serif" font-size="21" font-weight="600" fill="#64748B">डीमैट खाते में जमा कर दि…</text></g>
  </g>
</svg>
  <figcaption style="text-align:center;font-size:0.9rem;color:#64748B;margin-top:8px;">आदेश देने से लेकर अंतिम स्वामित्व मिलने तक एक शेयर सौदे के चार मुख्य चरण।</figcaption>
</figure>

## चरण 1: जब आदेश का मिलान ऑर्डर बुक से होता है

**शेयर बाज़ार एक इलेक्ट्रॉनिक नीलामी केंद्र है जो ऑर्डर बुक की सहायता से खरीदारों और विक्रेताओं का मिलान करता है।** जब आप अपने ट्रेडिंग ऐप पर ख़रीदने का आदेश देते हैं, तो आपका दलाल उस आदेश को NSE या BSE जैसे एक्सचेंज को भेज देता है।

एक्सचेंज के इंजन के भीतर, आदेश एक जीवंत कतार में रहते हैं। यह प्रणाली एक निश्चित मूल्य देने को तैयार खरीदारों का मिलान उस मूल्य को स्वीकार करने वाले विक्रेताओं से कराती है। इसमें सबसे पहले सर्वोत्तम मूल्य को, और फिर पहले आने वाले को प्राथमिकता मिलती है (*मूल्य-समय प्राथमिकता* )।

जब मिलान हो जाता है, तो सौदा निष्पादित माना जाता है। मूल्य निश्चित हो जाता है, और दोनों पक्ष कानूनी रूप से बँध जाते हैं। किंतु अभी तक न तो धन का लेन-देन हुआ है और न ही शेयरों का। काम पूरा करना केवल सौदे की सहमति भर है।

---

## चरण 2: क्लियरिंग निगम की मध्यस्थता

**यह सुनिश्चित करने के लिए कि कोई भी पक्ष मुकरे नहीं, क्लियरिंग निगम नोवेशन की प्रक्रिया के माध्यम से खरीदार और विक्रेता के बीच आ जाता है।** भारत में, NSE क्लियरिंग या इंडियन क्लियरिंग कॉर्पोरेशन जैसी संस्थाएँ केंद्रीय प्रतिपक्ष के रूप में कार्य करती हैं।

आदेश का मिलान होते ही, खरीदार और विक्रेता के बीच का सीधा कानूनी संबंध समाप्त हो जाता है:
- क्लियरिंग निगम प्रत्येक विक्रेता के लिए खरीदार बन जाता है।
- क्लियरिंग निगम प्रत्येक खरीदार के लिए विक्रेता बन जाता है।

यदि मूल विक्रेता अपने शेयर देने में चूक भी कर जाए, तो भी क्लियरिंग निगम नीलामी में शेयर ख़रीदकर खरीदार को आपूर्ति सुनिश्चित करता है। आपको कभी इस बात की चिंता नहीं करनी पड़ती कि दूसरी ओर बैठा कोई अज्ञात व्यक्ति अपनी बात निभाएगा या नहीं।

---

## चरण 3: बहुपक्षीय नेटिंग (लेखा-जोखा का समायोजन)

**क्लियरिंग निगम प्रत्येक सौदे के लिए अलग-अलग शेयरों और नकदी का लेन-देन नहीं करते; वे सबका आपस में समायोजन कर देते हैं।** हज़ारों दलाल पूरे व्यवसायी सत्र के दौरान वही शेयर ख़रीदते और बेचते रहते हैं।

एक ही सत्र के दौरान एक दलाल के लिए नेटिंग का यह उदाहरण देखें (*केवल समझाने के उद्देश्य से* ):

| ग्राहक की गतिविधि | कंपनी X के शेयर | नकदी का प्रवाह |
| --- | --- | --- |
| ग्राहक A ₹500 के भाव पर 100 शेयर ख़रीदता है | +100 शेयर | −₹50,000 |
| ग्राहक B ₹500 के भाव पर 40 शेयर बेचता है | −40 शेयर | +₹20,000 |
| **दलाल की कुल शुद्ध स्थिति** | **+60 शेयर** | **−₹30,000** |

140 अलग-अलग शेयरों और ₹70,000 का बार-बार लेन-देन करने के स्थान पर, क्लियरिंग निगम दलाल से केवल ₹30,000 नकद जमा करने और 60 शेयर प्राप्त करने को कहता है। इससे समग्र तंत्र का जोखिम घटता है और बाज़ार में नकदी की उपलब्धता सुगम बनी रहती है।

---

## चरण 4: डीमैट में निपटान

**निपटान विक्रेता को वास्तविक धन पहुँचाने और खरीदार के डीमैट खाते में इलेक्ट्रॉनिक शेयर जमा करने की प्रक्रिया है।** भारत में, शेयरों के सौदे **T+1 चक्र** पर निपटते हैं, जहाँ T का अर्थ कारोबारी दिन है। सोमवार को निश्चित हुआ सौदा मंगलवार को पूरा होता है।

दो केंद्रीय डिपॉजिटरी—NSDL और CDSL—भारतीय शेयरों को इलेक्ट्रॉनिक रूप में सुरक्षित रखती हैं, ठीक वैसे ही जैसे बैंक डिजिटल बही-खातों में धन रखते हैं। आपका डिपॉजिटरी प्रतिभागी (आपका दलाल या बैंक) आपकी ओर से खाता रखता है। निपटान के दिन, क्लियरिंग निगम विक्रेता के दलाल को शुद्ध राशि भेजता है और डिपॉजिटरी को खरीदार के डीमैट खाते में इलेक्ट्रॉनिक शेयर जमा करने का निर्देश देता है।

---

## यह प्रक्रिया क्या सुनिश्चित नहीं करती

- **काम पूरा करना बनाम निपटान:** आदेश के मिलान से लेन-देन का मूल्य शीघ्र निश्चित हो जाता है, किंतु संपत्ति का कानूनी स्वामित्व अगले कारोबारी दिन डिपॉजिटरी द्वारा निपटान पूरा होने पर ही स्थानांतरित होता है।
- **दलाल बनाम एक्सचेंज:** आपका दलाल केवल एक माध्यम और क्लियरिंग सदस्य है; दलाल स्वयं सौदों का मिलान नहीं करता और न ही आंतरिक रूप से मूल्य निश्चित करता है।
- **बाज़ार भाव के आदेश में मूल्य का अंतर:** बाज़ार भाव पर आदेश देने से स्क्रीन पर दिखे अंतिम मूल्य की कोई निश्चितता नहीं होती, क्योंकि आदेश का मिलान उस समय इंजन में उपलब्ध प्रस्तावों के आधार पर होता है जब आपका आदेश वहाँ पहुँचता है।
- **अवकाश के कारण चक्र में विलंब:** T+1 निपटान चक्र में केवल आधिकारिक क्लियरिंग कारोबारी दिनों की ही गणना होती है, अतः सप्ताहांत और एक्सचेंज अवकाश के दिनों में शेयरों का वास्तविक हस्तांतरण रुक जाता है।

---

## चाय की दुकान पर वापसी

मीरा कागज़ का कप कूड़ेदान में फेंकती है। "तुम्हारे दलाल ने आज सुबह 10:15 बजे भाव तो निश्चित कर दिया, किंतु क्लियरिंग निगम आज रात सभी हिसाबों का मिलान करेगा, और डिपॉजिटरी कल तुम्हारे डीमैट में शेयर जमा करेगी।"

अर्जुन पुष्टि वाली स्क्रीन को देखते हुए सिर हिलाता है। "अर्थात काम पूरा करना केवल एक अनुबंध है, और निपटान वास्तविक सुपुर्दगी।"

---

## याद रखने योग्य एक प्रश्न

*जब मैं स्क्रीन पर कोई सौदा निष्पादित देखता हूँ, तो क्या मुझे ज्ञात है कि शेयर की सुपुर्दगी की गारंटी कौन-सी संस्था देती है और कानूनी स्वामित्व वास्तव में कब स्थानांतरित होता है?*

**सीधी बात:** ऑर्डर मिलान और निपटान की कार्यप्रणाली को समझने से यह तो स्पष्ट हो जाता है कि सौदे सुरक्षित रूप से कैसे पूरे होते हैं, किंतु यह आपको काम पूरा करने और दीर्घकालिक स्वामित्व के बीच बाज़ार मूल्य में आने वाले उतार-चढ़ाव से नहीं बचा सकता।

---

## अपनी समझ परखें

**1. नोवेशन के दौरान क्लियरिंग निगम की मुख्य भूमिका क्या होती है?**

- **A.** यह एक्सचेंज पर प्रत्येक शेयर का शुरुआती मूल्य निश्चित करता है
- **B.** यह प्रतिपक्ष की चूक के जोखिम को समाप्त करने के लिए हर विक्रेता के लिए खरीदार और हर खरीदार के लिए विक्रेता के रूप में कार्य करता है
- **C.** यह आपके कागज़ी शेयर प्रमाणपत्रों को किसी ऑफ़लाइन लॉकर में रखता है
- **D.** यह खुदरा निवेशकों को बाज़ार भाव पर आदेश देने के लिए धन उधार देता है

<details><summary>उत्तर देखें</summary>

**B. यह प्रतिपक्ष की चूक के जोखिम को समाप्त करने के लिए हर विक्रेता के लिए खरीदार और हर खरीदार के लिए विक्रेता के रूप में कार्य करता है** — नोवेशन के माध्यम से, क्लियरिंग निगम दोनों पक्षों के बीच आ जाता है और केंद्रीय प्रतिपक्ष बनकर यह गारंटी देता है कि किसी एक पक्ष के मुकरने पर भी निपटान अवश्य पूरा होगा।

</details>

**2. भारत के T+1 निपटान चक्र के अंतर्गत, सामान्य बुधवार के व्यवसायी सत्र में ख़रीदे गए शेयर डीमैट में कब जमा होते हैं?**

- **A.** ऑर्डर मिलान के पाँच सेकंड के भीतर शीघ्र
- **B.** बाज़ार बंद होने के बाद बुधवार की शाम को
- **C.** गुरुवार को, बशर्ते गुरुवार एक सक्रिय निपटान दिन हो
- **D.** दो पूर्ण कार्य दिवसों के बाद शुक्रवार दोपहर को

<details><summary>उत्तर देखें</summary>

**C. गुरुवार को, बशर्ते गुरुवार एक सक्रिय निपटान दिन हो** — T+1 का अर्थ है कि निपटान सौदे के दिन T के एक कारोबारी दिन बाद पूरा होता है। बुधवार को हुआ सौदा गुरुवार को निपटता है, बशर्ते वह कार्य दिवस हो।

</details>

**3. बहुपक्षीय नेटिंग से वित्तीय बाज़ार को क्या लाभ होता है?**

- **A.** यह कई सारे सौदों को नकदी और शेयरों के एकल शुद्ध हस्तांतरण में समेट देती है, जिससे पूरे तंत्र की देनदारियाँ कम हो जाती हैं
- **B.** यह सुनिश्चित करती है कि भारी उतार-चढ़ाव वाले सत्रों में शेयरों के मूल्य कभी न गिरें
- **C.** यह इक्विटी शेयरों को स्वतः ही निश्चित-आय वाले ऋणपत्रों में बदल देती है
- **D.** यह सभी एक्सचेंजों पर दलालों के सभी ट्रेडिंग शुल्कों को समाप्त कर देती है

<details><summary>उत्तर देखें</summary>

**A. यह कई सारे सौदों को नकदी और शेयरों के एकल शुद्ध हस्तांतरण में समेट देती है, जिससे पूरे तंत्र की देनदारियाँ कम हो जाती हैं** — नेटिंग सभी प्रतिभागियों की कुल ख़रीद और बिक्री का योग करके दलालों को केवल शुद्ध शेष का निपटान करने की सुविधा देती है, जिससे हर सौदे के लिए अलग से नकदी और शेयर नहीं भेजने पड़ते।

</details>

**4. भारत में निवेशकों के शेयरों के स्वामित्व का इलेक्ट्रॉनिक रिकॉर्ड कौन-से संस्थान रखते हैं?**

- **A.** भारतीय रिज़र्व बैंक और वाणिज्यिक सार्वजनिक बैंक
- **B.** वैश्विक कमोडिटी एक्सचेंजों के केंद्रीय मिलान इंजन
- **C.** डीमैट खातों के माध्यम से NSDL और CDSL जैसी डिपॉजिटरी
- **D.** स्थानीय नगरपालिका कर पंजीकरण कार्यालय

<details><summary>उत्तर देखें</summary>

**C. डीमैट खातों के माध्यम से NSDL और CDSL जैसी डिपॉजिटरी** — भारत में, डिपॉजिटरी (NSDL और CDSL) डिपॉजिटरी प्रतिभागियों के माध्यम से इलेक्ट्रॉनिक रूप में इक्विटी प्रतिभूतियों की सुरक्षित अभिरक्षा रखती हैं।

</details>

---

*यह मार्गदर्शिका केवल सामान्य शैक्षिक उद्देश्य के लिए है। यह बाज़ार और आर्थिक आँकड़ों की कार्यप्रणाली समझाती है और व्यक्तिगत वित्तीय, निवेश या कर परामर्श नहीं है।*

### आगे पढ़ें

- **संबंधित मार्गदर्शिकाएँ:** [What the NIFTY 50 Actually Is](/hi/guides/what-is-nifty-50/) · [How to Read FII, DII, and SIP Flows Without Guessing the Cause](/hi/guides/reading-fii-dii-sip-flows/)
- **शब्दावली:** [ऑर्डर बुक](/hi/glossary/#order-book) · [नोवेशन](/hi/glossary/#novation) · [केंद्रीय प्रतिपक्ष](/hi/glossary/#central-counterparty) · [बहुपक्षीय नेटिंग](/hi/glossary/#multilateral-netting) · [T+1 निपटान](/hi/glossary/#t-1-settlement) · [डिपॉजिटरी](/hi/glossary/#depository)
